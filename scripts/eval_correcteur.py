"""Évalue un modèle correcteur (avant ou après affinage) sur le jeu de test, avec vLLM (Kaggle 2× T4).

Entrée : data/final/test_eval.jsonl (échantillon du test : mêmes exemples en version propre et OCR, cf. make_test_eval)
Sortie : <out>/eval_<modele>.jsonl (prédictions) + ligne de métriques dans <out>/eval_resume.jsonl

Métriques (par rapport aux notes imposées par construction) :
  - json_valide : sortie exploitable avec tous les critères
  - accord_criteres : % de critères dont la décision (accordé / refusé) est la bonne
  - faux_accordes / faux_refuses : critères ratés accordés, critères validés refusés
  - mae_relative : écart moyen |note prédite − note attendue| / note max de la question
  - qwk : kappa pondéré quadratique sur la note de la question en quarts de point
  - séparément pour les copies propres et bruitées OCR

Usage :
  python eval_correcteur.py --root /kaggle/input/correcteur-data --out /kaggle/working --model qwen3_4b
  python eval_correcteur.py --make-test-eval          (local : construit test_eval.jsonl, 300 exemples × 2 versions)
"""
import argparse
import json
import pathlib
import random
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

BASE = dict(dtype="half", tensor_parallel_size=2, max_model_len=4096, gpu_memory_utilization=0.90)
MODELS = {
    "qwen3_4b": dict(llm=dict(BASE, model="Qwen/Qwen3-4B-Instruct-2507"), chat_kwargs=None),
    "qwen3_1_7b": dict(llm=dict(BASE, model="Qwen/Qwen3-1.7B"), chat_kwargs={"enable_thinking": False}),
    "smollm3_3b": dict(llm=dict(BASE, model="HuggingFaceTB/SmolLM3-3B"), chat_kwargs={"enable_thinking": False}),
    "ministral_8b": dict(llm=dict(BASE, model="mistralai/Ministral-3-8B-Instruct-2512-BF16", tokenizer_mode="mistral",
                                  config_format="mistral", load_format="mistral", limit_mm_per_prompt={"image": 0}),
                         chat_kwargs=None),
}
SAMPLING = dict(temperature=0.0, max_tokens=700)


def make_test_eval(root, n=300):
    rows = {v: {r["meta"]["id"]: r for r in P.read_jsonl(root / "data" / "final" / f"test_{v}.jsonl")} for v in ("propre", "ocr")}
    ids = sorted(rows["propre"])
    random.Random(7).shuffle(ids)
    # échantillon stratifié par source pour garder copies par question, copies d'élèves et pilote
    par_source = {}
    for i in ids:
        par_source.setdefault(rows["propre"][i]["meta"]["source"], []).append(i)
    total = len(ids)
    choisis = []
    for src, lst in par_source.items():
        choisis += lst[: max(1, round(n * len(lst) / total))]
    out = [rows[v][i] for i in choisis for v in ("propre", "ocr") if i in rows[v]]
    P.write_jsonl(root / "data" / "final" / "test_eval.jsonl", out)
    print(f"test_eval.jsonl : {len(choisis)} exemples × 2 versions = {len(out)} lignes")


def qwk(y, p, k):
    """Kappa pondéré quadratique (classes 0..k-1)."""
    import itertools
    n = len(y)
    if n == 0:
        return 0.0
    O = [[0] * k for _ in range(k)]
    for a, b in zip(y, p):
        O[a][b] += 1
    ha, hb = [sum(r) for r in O], [sum(O[i][j] for i in range(k)) for j in range(k)]
    num = den = 0.0
    for i, j in itertools.product(range(k), range(k)):
        w = (i - j) ** 2 / (k - 1) ** 2
        num += w * O[i][j]
        den += w * ha[i] * hb[j] / n
    return 1 - num / den if den else 0.0


def metriques(rows):
    crit_ok = crit_tot = fa = fr = n_val = 0
    y, p, mae = [], [], []
    for r in rows:
        att = json.loads(r["attendu"])
        pred = r["pred"]
        amap = {c["id"]: c["points"] for c in att["criteres"]}
        pmap = {}
        if isinstance(pred, dict):
            for c in pred.get("criteres") or []:
                if isinstance(c, dict) and c.get("id") in amap:
                    try:
                        pmap[c["id"]] = float(c.get("points", 0))
                    except (TypeError, ValueError):
                        pass
        valide = set(pmap) == set(amap)
        n_val += valide
        note_p = 0.0
        for cid, pts in amap.items():
            pa = pts > 0
            pp = pmap.get(cid, 0) > 0
            crit_tot += 1
            crit_ok += pa == pp
            fa += (not pa) and pp
            fr += pa and not pp
            note_p += r["meta_max"][cid] if pp else 0
        mx = sum(r["meta_max"].values())
        mae.append(abs(note_p - att["note"]) / mx if mx else 0)
        y.append(round(att["note"] * 4))
        p.append(round(note_p * 4))
    k = max(y + p + [1]) + 1
    return {"n": len(rows), "json_valide": round(n_val / max(len(rows), 1), 3),
            "accord_criteres": round(crit_ok / max(crit_tot, 1), 3), "faux_accordes": fa, "faux_refuses": fr,
            "mae_relative": round(sum(mae) / max(len(mae), 1), 3), "qwk": round(qwk(y, p, k), 3)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(pathlib.Path(__file__).resolve().parents[1]))
    ap.add_argument("--out", default=".")
    ap.add_argument("--model", choices=list(MODELS))
    ap.add_argument("--make-test-eval", action="store_true")
    a = ap.parse_args()
    root, out = pathlib.Path(a.root), pathlib.Path(a.out)
    if a.make_test_eval:
        return make_test_eval(root)
    rows = P.read_jsonl(root / "data" / "final" / "test_eval.jsonl")
    exercises = P.load_exercises(root)
    from vllm import LLM, SamplingParams
    m = MODELS[a.model]
    t0 = time.time()
    llm = LLM(**m["llm"])
    t_load = time.time() - t0
    chat_kw = {"chat_template_kwargs": m["chat_kwargs"]} if m["chat_kwargs"] else {}
    t0 = time.time()
    outs = llm.chat([r["messages"][:2] for r in rows], SamplingParams(**SAMPLING), use_tqdm=True, **chat_kw)
    t_gen = time.time() - t0
    res = []
    for r, o in zip(rows, outs):
        _, q = P.get_question(exercises, r["meta"]["exercice_id"], r["meta"]["question_id"])
        res.append({"id": r["meta"]["id"], "version": r["meta"]["version"], "source": r["meta"]["source"],
                    "attendu": r["messages"][2]["content"], "pred": P.extract_json(o.outputs[0].text),
                    "sortie": o.outputs[0].text, "meta_max": {c["id"]: c["points"] for c in q["criteres"]}})
    P.write_jsonl(out / f"eval_{a.model}.jsonl", res)
    resume = {"modele": a.model, "chargement_s": round(t_load), "generation_s": round(t_gen),
              "tout": metriques(res),
              "propre": metriques([r for r in res if r["version"] == "propre"]),
              "ocr": metriques([r for r in res if r["version"] == "ocr"])}
    print("RESUME " + json.dumps(resume, ensure_ascii=False), flush=True)
    with open(out / "eval_resume.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(resume, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
