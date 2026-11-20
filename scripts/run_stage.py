"""Exécute une étape de génération avec vLLM (prévu pour Kaggle, 2× T4, ou Colab).

Étapes :
  copies   : rédige les copies des fiches dont generateur == --gen        → copies.jsonl
  justifs  : rédige justifications + commentaire (notes imposées)          → justifs.jsonl
  aveugle  : recorrige les copies (propres) SANS connaître la note cible  → aveugle.jsonl

Chaque étape est reprenable : les spec_id déjà présents dans le fichier de sortie sont sautés.
Lancer chaque étape dans un processus séparé (le GPU est libéré à la fin du processus).

Exemples :
  python run_stage.py --root /kaggle/input/correcteur-data --out /kaggle/working --stage copies --gen qwen
  python run_stage.py --root ... --out ... --stage copies --gen ministral
  python run_stage.py --root ... --out ... --stage justifs --model qwen
  python run_stage.py --root ... --out ... --stage aveugle --model ministral
Options : --limit 200 (pilote), --shard 0/3 (découpe en 3 morceaux), --chunk 256
"""
import argparse
import json
import pathlib
import random
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

# Modèles (tous sous licence Apache 2.0). dtype="half" obligatoire sur T4 (pas de bf16).
MODELS = {
    "qwen": dict(
        llm=dict(model="Qwen/Qwen3-14B-AWQ", quantization="awq", dtype="half", tensor_parallel_size=2,
                 max_model_len=4096, gpu_memory_utilization=0.90, enforce_eager=False),
        chat_kwargs={"enable_thinking": False},
    ),
    "ministral": dict(
        llm=dict(model="mistralai/Ministral-3-8B-Instruct-2512-BF16", dtype="half", tensor_parallel_size=2,
                 tokenizer_mode="mistral", config_format="mistral", load_format="mistral",
                 max_model_len=4096, gpu_memory_utilization=0.90, limit_mm_per_prompt={"image": 0}),
        chat_kwargs=None,
    ),
    # Solution de secours si Ministral ne se charge pas avec la version de vLLM disponible.
    "qwen25": dict(
        llm=dict(model="Qwen/Qwen2.5-7B-Instruct-AWQ", quantization="awq", dtype="half", tensor_parallel_size=2,
                 max_model_len=4096, gpu_memory_utilization=0.90),
        chat_kwargs=None,
    ),
}

SAMPLING = {
    "copies": dict(temperature=0.85, top_p=0.95, max_tokens=700),
    "justifs": dict(temperature=0.3, top_p=0.9, max_tokens=700),
    "aveugle": dict(temperature=0.0, max_tokens=700),
}
OUTFILE = {"copies": "copies.jsonl", "justifs": "justifs.jsonl", "aveugle": "aveugle.jsonl"}


def shard_filter(items, shard):
    if not shard:
        return items
    i, n = map(int, shard.split("/"))
    return [x for k, x in enumerate(items) if k % n == i]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="dossier contenant data/, config/, prompts/")
    ap.add_argument("--out", required=True, help="dossier de sortie (ex. /kaggle/working)")
    ap.add_argument("--stage", choices=["copies", "justifs", "aveugle"], required=True)
    ap.add_argument("--gen", help="pour --stage copies : générateur dont on traite les fiches (qwen, ministral)")
    ap.add_argument("--model", help="clé de MODELS (par défaut : --gen pour copies, qwen pour justifs, ministral pour aveugle)")
    ap.add_argument("--specs", default="data/specs.jsonl", help="chemin relatif à --root")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--shard", default=None)
    ap.add_argument("--chunk", type=int, default=256)
    args = ap.parse_args()

    root, out = pathlib.Path(args.root), pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    cfg = P.load_json(root / "config" / "generation.json")
    profils = P.load_json(root / "config" / "profils.json")
    exercises = P.load_exercises(root)
    prompts = P.load_prompts(root)
    specs = P.read_jsonl(root / args.specs)
    exemples = P.load_exemples(root)  # copies de référence injectées dans le prompt de rédaction

    model_key = args.model or {"copies": args.gen, "justifs": "qwen", "aveugle": "ministral"}[args.stage]
    if model_key not in MODELS:
        sys.exit(f"Modèle inconnu : {model_key}")

    out_path = out / OUTFILE[args.stage]
    done = {r["spec_id"] for r in P.read_jsonl(out_path)}

    # ---- sélection des fiches à traiter ----
    if args.stage == "copies":
        if not args.gen:
            sys.exit("--gen est obligatoire pour --stage copies")
        todo = [s for s in specs if s["generateur"] == args.gen]
    else:
        copies = {r["spec_id"]: r for r in P.read_jsonl(out / "copies.jsonl")}
        todo = [s for s in specs if s["spec_id"] in copies]
    todo = shard_filter(todo, args.shard)
    todo = [s for s in todo if s["spec_id"] not in done]
    if args.limit:
        todo = todo[: args.limit]
    print(f"[{args.stage}] modèle={model_key} — {len(todo)} fiches à traiter ({len(done)} déjà faites)", flush=True)
    if not todo:
        return

    # ---- construction des prompts ----
    def messages_for(s):
        if args.stage == "copies":
            return P.build_generation_messages(s, exercises, profils, prompts, exemples)
        c = copies[s["spec_id"]]
        if args.stage == "justifs":
            return P.build_justification_messages(s, exercises, c["copie"], prompts)
        # QC : on vérifie que le TEXTE respecte la fiche → copie propre (le bruit OCR faisait sanctionner des
        # coquilles par le correcteur aveugle). Le bruit reste utilisé dans le dataset d'entraînement.
        return P.build_grader_messages(exercises, s["exercice_id"], s["question_id"], c["copie"], prompts)

    from vllm import LLM, SamplingParams  # import tardif : le reste du fichier tourne sans GPU

    import torch
    m = MODELS[model_key]
    llm_kwargs = dict(m["llm"])
    n_gpu = max(1, torch.cuda.device_count())
    llm_kwargs["tensor_parallel_size"] = min(llm_kwargs.get("tensor_parallel_size", 1), n_gpu)
    print(f"GPU détectés : {n_gpu} ({torch.cuda.get_device_name(0) if n_gpu else 'aucun'}) — tensor_parallel_size={llm_kwargs['tensor_parallel_size']}", flush=True)
    llm = LLM(**llm_kwargs)
    sp = SamplingParams(**SAMPLING[args.stage])
    chat_kw = {"chat_template_kwargs": m["chat_kwargs"]} if m["chat_kwargs"] else {}

    cer = cfg["bruit_ocr"]["cer"]
    t0, n_done = time.time(), 0
    for i in range(0, len(todo), args.chunk):
        batch = todo[i: i + args.chunk]
        outs = llm.chat([messages_for(s) for s in batch], sp, use_tqdm=True, **chat_kw)
        rows = []
        for s, o in zip(batch, outs):
            txt = o.outputs[0].text
            row = {"spec_id": s["spec_id"], "modele": m["llm"]["model"], "sortie_brute": txt}
            if args.stage == "copies":
                copie = P.clean_copy(txt)
                row["copie"] = copie
                row["copie_ocr"] = P.add_ocr_noise(copie, cer, random.Random("ocr|" + s["spec_id"]))
            rows.append(row)
        P.write_jsonl(out_path, rows, mode="a")
        n_done += len(batch)
        el = time.time() - t0
        print(f"  {n_done}/{len(todo)} — {el / 60:.1f} min écoulées — {n_done / el * 60:.0f} fiches/min", flush=True)


if __name__ == "__main__":
    main()
