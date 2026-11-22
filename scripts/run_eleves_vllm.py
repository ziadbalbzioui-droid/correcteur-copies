"""Copies COMPLÈTES par élève avec un modèle ouvert sous vLLM (Kaggle, 2× T4) : alternative gratuite aux sous-agents Haiku.

Une requête = un élève × un exercice (fiche de data/eleves/fiches_eleves.jsonl.gz). Le prompt place d'abord les
consignes puis l'exercice (préfixe commun à tous les élèves de l'exercice → cache de préfixe vLLM), puis le portrait
de l'élève et ses critères imposés. Sortie : un objet JSON {reponses, justifications, reports_erreur, ajustement},
contraint par un schéma JSON quand la version de vLLM le permet (sorties structurées).

Exemples :
  python run_eleves_vllm.py --root /kaggle/input/correcteur-data --out /kaggle/working --model qwen36_a3b --bench 24 --subset haiku
  python run_eleves_vllm.py --root ... --out ... --model qwen36_a3b --subset haiku          # pilote comparable à Haiku
  python run_eleves_vllm.py --root ... --out ... --model qwen36_a3b --shard 0/3            # production, reprenable
"""
import argparse
import glob
import gzip
import json
import pathlib
import re
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_batches_eleves as MB  # noqa: E402
import pipeline as P  # noqa: E402

COMMUN = dict(dtype="half", tensor_parallel_size=2, max_model_len=12288, gpu_memory_utilization=0.92,
              limit_mm_per_prompt={"image": 0, "video": 0})
MODELS = {  # tous en 4 bits (AWQ/GPTQ), seuls formats utilisables sur T4 (pas de bf16, FP8 ni NVFP4)
    "qwen36_a3b": dict(llm=dict(COMMUN, model="palmfuture/Qwen3.6-35B-A3B-GPTQ-Int4", enforce_eager=True,
                                gpu_memory_utilization=0.97, max_model_len=8192, max_num_seqs=16,
                                max_num_batched_tokens=2048),  # 24 Go de poids sur 2×15 Go : peu de marge
                       chat_kwargs={"enable_thinking": False}),          # MoE 35B, 3B actifs : rapide
    "qwen36_27b": dict(llm=dict(COMMUN, model="QuantTrio/Qwen3.6-27B-AWQ", max_num_seqs=48),  # cache « Mamba » limité
                       chat_kwargs={"enable_thinking": False}),          # dense 27B : meilleur ?, plus lent
    "gemma4_a4b": dict(llm=dict(model="cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit", **COMMUN),
                       chat_kwargs=None, attention="FLEX_ATTENTION"),    # Triton : mémoire partagée du T4 insuffisante
    "qwen3_14b": dict(llm=dict(model="Qwen/Qwen3-14B-AWQ", quantization="awq", dtype="half", tensor_parallel_size=2,
                               max_model_len=12288, gpu_memory_utilization=0.92),
                      chat_kwargs={"enable_thinking": False}),           # référence du pilote précédent
}
SAMPLING = dict(temperature=0.8, top_p=0.95, max_tokens=4096)

SYSTEME = "Tu rédiges des copies d'élèves de terminale (physique-chimie) pour entraîner un correcteur automatique. Tu réponds uniquement par l'objet JSON demandé."

REGLES = MB.CONSIGNES.split("## Règles absolues", 1)[1].split("## Sortie", 1)[0]  # mêmes règles que pour Haiku
REGLES = REGLES.replace("ajoute \"Qx.Cy\" à la liste \"reports_erreur\"", "ajoute \"Qx.Cy\" à la liste \"reports_erreur\"")


def prompt_exercice(ex):
    lignes = [f"## Exercice : {ex['titre']}", f"Contexte et données : {ex['contexte']}", "",
              "### Questions (corrigé pour toi seulement)"]
    for q in ex["questions"]:
        if q["textuel"]:
            lignes.append(f"- {q['id']} ({P.fmt_pts(q['points'])} pt) : {q['enonce']}\n  Corrigé : {q['corrige']}")
    return "\n".join(lignes)


def prompt_eleve(eleve, fi):
    parts = [f"## Élève {eleve['id']}", MB.portrait(eleve), ""]
    for fq in fi["questions"]:
        parts.append(f"#### {fq['question_id']}\n{MB.question_fiche(fq)}\n")
    return "\n".join(parts)


def sortie_attendue(fi):
    qs = [fq["question_id"] for fq in fi["questions"]]
    return (f"## Sortie\nRéponds UNIQUEMENT par un objet JSON (pas de texte autour, pas de ```), de la forme :\n"
            f"{{\"reponses\": {{\"{qs[0]}\": \"...\", ...}}, \"justifications\": {{\"{qs[0]}\": {{\"C1\": \"...\"}}, ...}}, "
            f"\"reports_erreur\": [], \"ajustement\": null}}\n"
            f"Questions à inclure, dans l'ordre : {', '.join(qs)} (réponse \"\" pour une question NON TRAITÉE, sans "
            f"justification). Chaque réponse commence par le numéro de la question écrit dans le style de l'élève ; les "
            f"étapes à l'intérieur d'une réponse ne sont jamais numérotées comme des questions. L'orthographe, les accents "
            f"et les tics de l'élève doivent être VISIBLES dans les parties rédigées.")


def schema(fi):
    rep = {fq["question_id"]: {"type": "string"} for fq in fi["questions"]}
    just = {fq["question_id"]: {"type": "object", "properties": {c["id"]: {"type": "string"} for c in fq["criteres"]},
                                "required": [c["id"] for c in fq["criteres"]], "additionalProperties": False}
            for fq in fi["questions"] if fq["cas"] != "non_traitee"}
    return {"type": "object", "additionalProperties": False,
            "required": ["reponses", "justifications", "reports_erreur", "ajustement"],
            "properties": {
                "reponses": {"type": "object", "properties": rep, "required": list(rep), "additionalProperties": False},
                "justifications": {"type": "object", "properties": just, "required": list(just), "additionalProperties": False},
                "reports_erreur": {"type": "array", "items": {"type": "string"}},
                "ajustement": {"type": ["string", "null"]}}}


def charger_fiches(root):
    """fiches_eleves.jsonl.gz en local ; Kaggle décompresse automatiquement les .gz d'un dataset → fiches_eleves.jsonl."""
    d = pathlib.Path(root) / "data" / "eleves"
    for f in [d / "fiches_eleves.jsonl.gz", d / "fiches_eleves.jsonl"] + sorted(pathlib.Path(root).rglob("fiches_eleves*")):
        if f.is_file():
            with open(f, "rb") as fb:
                gz = fb.read(2) == b"\x1f\x8b"
            lignes = gzip.open(f, "rt", encoding="utf-8") if gz else open(f, encoding="utf-8")
            return [json.loads(l) for l in lignes if l.strip()]
    sys.exit(f"fiches introuvables ; contenu de {d} : {sorted(p.name for p in d.iterdir()) if d.exists() else 'absent'}")


def valider(parsed, fi):
    """Mêmes contrôles que check_eleves.py. Renvoie la liste des problèmes (vide = copie valide)."""
    if not isinstance(parsed, dict):
        return ["JSON invalide"]
    rep, just, pb = parsed.get("reponses") or {}, parsed.get("justifications") or {}, set()
    for fq in fi["questions"]:
        q = fq["question_id"]
        if q not in rep:
            pb.add("question manquante")
            continue
        texte = str(rep[q])
        if fq["cas"] == "non_traitee":
            if texte.strip():
                pb.add("question non traitée remplie")
            continue
        if not texte.strip():
            pb.add("réponse vide")
        if any(c["id"] not in (just.get(q) or {}) for c in fq["criteres"]):
            pb.add("justification manquante")
        if re.search(r"\$|\\frac|\\text|\*\*(?!\d)", texte):
            pb.add("LaTeX/Markdown")
    return sorted(pb)


def assurer_libcuda():
    """Kaggle : FlashInfer compile ses noyaux à la volée et lie -lcuda, cherché dans /usr/local/cuda/lib64/stubs où il
    n'existe pas. On cherche le vrai libcuda.so* (monté par le pilote) et on le lie à cet endroit."""
    import ctypes.util
    import os
    import subprocess
    cible_dir = pathlib.Path("/usr/local/cuda/lib64/stubs")
    if (cible_dir / "libcuda.so").exists():
        return
    trouve = []
    try:
        trouve += [l.split("=>")[-1].strip() for l in subprocess.run(["ldconfig", "-p"], capture_output=True, text=True).stdout.splitlines() if "libcuda.so" in l]
    except Exception:
        pass
    for motif in ("/usr/lib/x86_64-linux-gnu/libcuda.so*", "/usr/lib64/libcuda.so*", "/usr/local/nvidia/lib64/libcuda.so*",
                  "/usr/local/nvidia/lib/libcuda.so*", "/usr/local/cuda*/**/libcuda.so*", "/opt/**/libcuda.so*"):
        trouve += glob.glob(motif, recursive=True)
    nom = ctypes.util.find_library("cuda")
    trouve = [f for f in trouve if os.path.exists(f)]
    print(f"libcuda trouvé : {trouve[:4]} (find_library : {nom})", flush=True)
    # on écarte les liens cassés et les copies d'autres logiciels (julia…) ; on préfère la bibliothèque du pilote
    trouve = [os.path.realpath(f) for f in trouve if os.path.exists(os.path.realpath(f)) and "julia" not in f]
    trouve.sort(key=lambda f: (0 if "/nvidia/" in f else 1))
    if trouve:
        # /usr/local/cuda/lib64/stubs est en lecture seule sur Kaggle : lien dans /tmp + LIBRARY_PATH (lu par gcc/ld,
        # hérité par les processus de vLLM et par la compilation ninja de FlashInfer)
        d = pathlib.Path("/tmp/libcuda_lien")
        d.mkdir(exist_ok=True)
        lien = d / "libcuda.so"
        if not lien.exists():
            os.symlink(trouve[0], lien)
        for var in ("LIBRARY_PATH", "LD_LIBRARY_PATH"):
            os.environ[var] = f"{d}:" + os.environ.get(var, "")
        print(f"lien créé : {lien} → {trouve[0]} ; LIBRARY_PATH={os.environ['LIBRARY_PATH']}", flush=True)


def sampling_params(SamplingParams, fi, guide):
    if guide:
        try:  # vLLM récent
            from vllm.sampling_params import StructuredOutputsParams
            return SamplingParams(**SAMPLING, structured_outputs=StructuredOutputsParams(json=schema(fi)))
        except Exception:
            try:  # vLLM plus ancien
                from vllm.sampling_params import GuidedDecodingParams
                return SamplingParams(**SAMPLING, guided_decoding=GuidedDecodingParams(json=schema(fi)))
            except Exception:
                pass
    return SamplingParams(**SAMPLING)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", required=True, choices=list(MODELS))
    ap.add_argument("--subset", choices=["tout", "haiku"], default="tout",
                    help="haiku : seulement les (élève, exercice) déjà rédigés par Haiku (comparaison)")
    ap.add_argument("--bench", type=int, default=0, help="n'écrit que N copies et affiche vitesse + validité")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--shard", default=None)
    ap.add_argument("--chunk", type=int, default=128)
    ap.add_argument("--sans-schema", action="store_true", help="désactive les sorties structurées")
    a = ap.parse_args()

    root, out = pathlib.Path(a.root), pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    exercises = P.load_exercises(root)
    eleves = {e["id"]: e for e in json.load(open(root / "data" / "eleves" / "eleves.json", encoding="utf-8"))}
    fiches = charger_fiches(root)
    if a.subset == "haiku":
        faits = set()
        for f in glob.glob(str(root / "data" / "copies_eleves" / "eleves_*.json")):
            try:
                faits |= {f"{it['eleve_id']}__{it['exercice_id']}" for it in json.load(open(f, encoding="utf-8"))}
            except Exception:
                pass
        fiches = [fi for fi in fiches if fi["fiche_id"] in faits]
    if a.shard:
        i, n = map(int, a.shard.split("/"))
        fiches = [fi for k, fi in enumerate(fiches) if k % n == i]
    nom = f"bench_{a.model}.jsonl" if a.bench else f"eleves_{a.model}.jsonl"
    out_path = out / nom
    done = {r["fiche_id"] for r in P.read_jsonl(out_path)}
    todo = [fi for fi in fiches if fi["fiche_id"] not in done]
    if a.bench:
        # échantillon varié : un exercice différent par copie autant que possible
        vus, ech = set(), []
        for fi in todo:
            if fi["exercice_id"] not in vus:
                ech.append(fi)
                vus.add(fi["exercice_id"])
        todo = (ech + [fi for fi in todo if fi not in ech])[: a.bench]
    elif a.limit:
        todo = todo[: a.limit]
    todo.sort(key=lambda fi: fi["exercice_id"])  # regroupe par exercice → cache de préfixe
    print(f"[{a.model}] {len(todo)} copies à rédiger ({len(done)} déjà faites)", flush=True)
    if not todo:
        return

    assurer_libcuda()
    from vllm import LLM, SamplingParams  # import tardif
    m = MODELS[a.model]
    t_load = time.time()
    kw = dict(m["llm"], enable_prefix_caching=True)
    if m.get("attention"):
        try:
            llm = LLM(**kw, attention_config={"backend": m["attention"]})
        except TypeError:
            llm = LLM(**kw, attention_backend=m["attention"])
    else:
        llm = LLM(**kw)
    t_load = time.time() - t_load
    chat_kw = {"chat_template_kwargs": m["chat_kwargs"]} if m["chat_kwargs"] else {}

    def messages(fi):
        ex = exercises[fi["exercice_id"]]
        user = (f"# Règles\n{REGLES}\n{prompt_exercice(ex)}\n\n---\n{prompt_eleve(eleves[fi['eleve_id']], fi)}\n"
                f"{sortie_attendue(fi)}")
        return [{"role": "system", "content": SYSTEME}, {"role": "user", "content": user}]

    t0, n_ok, n_tok, n_done = time.time(), 0, 0, 0
    for i in range(0, len(todo), a.chunk):
        batch = todo[i: i + a.chunk]
        sps = [sampling_params(SamplingParams, fi, not a.sans_schema) for fi in batch]
        outs = llm.chat([messages(fi) for fi in batch], sps, use_tqdm=True, **chat_kw)
        rows = []
        for fi, o in zip(batch, outs):
            txt = o.outputs[0].text
            parsed = P.extract_json(txt)
            pb = valider(parsed, fi)
            n_ok += not pb
            n_tok += len(o.outputs[0].token_ids)
            rows.append({"fiche_id": fi["fiche_id"], "eleve_id": fi["eleve_id"], "exercice_id": fi["exercice_id"],
                         "modele": m["llm"]["model"], "problemes": pb, "copie": parsed, "sortie_brute": txt})
        P.write_jsonl(out_path, rows, mode="a")
        n_done += len(batch)
        el = time.time() - t0
        print(f"  {n_done}/{len(todo)} — {el / 60:.1f} min — {n_done / el * 60:.1f} copies/min — "
              f"{n_tok / el:.0f} tokens/s — valides {n_ok}/{n_done}", flush=True)
    resume = {"modele": a.model, "chargement_s": round(t_load), "copies": n_done, "valides": n_ok,
              "copies_par_min": round(n_done / (time.time() - t0) * 60, 2), "tokens_par_s": round(n_tok / (time.time() - t0)),
              "tokens_par_copie": round(n_tok / max(n_done, 1))}
    print("RESUME " + json.dumps(resume), flush=True)
    with open(out / "bench_resume.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(resume) + "\n")


if __name__ == "__main__":
    main()
