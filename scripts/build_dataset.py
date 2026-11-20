"""Assemble le dataset final au format conversationnel (compatible Unsloth / TRL SFTTrainer).

Entrées : data/specs.jsonl, data/generated/{copies,justifs,qc}.jsonl
Sorties : data/final/train.jsonl, val.jsonl, test_synth.jsonl

Chaque ligne : {"messages": [system, user, assistant], "meta": {...}}
  - system/user : EXACTEMENT le prompt du correcteur (prompts/correcteur_*.txt), avec la copie
    bruitée façon OCR (proportion bruit_ocr.p_version_bruitee) ou propre ;
  - assistant  : JSON {criteres, note, commentaire} dont les points sont ceux de la fiche.
Séparation par exercice (config split) : val et test_synth = sujets jamais vus à l'entraînement.
"""
import argparse
import collections
import json
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", default=str(ROOT / "data" / "generated"))
    ap.add_argument("--out", default=str(ROOT / "data" / "final"))
    ap.add_argument("--garder-rejets", action="store_true", help="ignorer le verdict du QC (déconseillé)")
    args = ap.parse_args()
    gdir, odir = pathlib.Path(args.gen), pathlib.Path(args.out)

    cfg = P.load_json(ROOT / "config" / "generation.json")
    exercises = P.load_exercises(ROOT)
    prompts = P.load_prompts(ROOT)
    specs = {s["spec_id"]: s for s in P.read_jsonl(ROOT / "data" / "specs.jsonl")}
    specs.update({s["spec_id"]: s for s in P.read_jsonl(gdir / "specs.jsonl")})  # fiches propres au dossier (import manuel)
    copies = {r["spec_id"]: r for r in P.read_jsonl(gdir / "copies.jsonl")}
    justifs = {r["spec_id"]: r for r in P.read_jsonl(gdir / "justifs.jsonl")}
    qc = {r["spec_id"]: r for r in P.read_jsonl(gdir / "qc.jsonl")}
    if not qc and not args.garder_rejets:
        sys.exit("qc.jsonl absent : lancer d'abord scripts/qc.py")

    val, test = set(cfg["split"]["val"]), set(cfg["split"]["test_synth"])
    p_bruit = cfg["bruit_ocr"]["p_version_bruitee"]
    splits = collections.defaultdict(list)
    for sid, c in copies.items():
        s = specs.get(sid)
        if not s or sid not in justifs:
            continue
        if not args.garder_rejets and not qc.get(sid, {}).get("ok"):
            continue
        cible = P.target_from_justification(s, P.extract_json(justifs[sid]["sortie_brute"]))
        if cible is None:
            continue
        bruitee = random.Random("split|" + sid).random() < p_bruit
        copie = c["copie_ocr"] if bruitee else c["copie"]
        msgs = P.build_grader_messages(exercises, s["exercice_id"], s["question_id"], copie, prompts)
        msgs.append({"role": "assistant", "content": json.dumps(cible, ensure_ascii=False)})
        split = "val" if s["exercice_id"] in val else "test_synth" if s["exercice_id"] in test else "train"
        splits[split].append({"messages": msgs, "meta": {
            "spec_id": sid, "exercice_id": s["exercice_id"], "question_id": s["question_id"], "cas": s["cas"],
            "profil": s["profil"], "note_cible": s["note_cible"], "note_max": s["note_max"],
            "copie_bruitee": bruitee, "generateur": s["generateur"]}})

    for name in ("train", "val", "test_synth"):
        rows = splits[name]
        random.Random(0).shuffle(rows)
        P.write_jsonl(odir / f"{name}.jsonl", rows)
        n_ex = len({r["meta"]["exercice_id"] for r in rows})
        print(f"{name:10s} : {len(rows):6d} exemples, {n_ex} exercices → {odir / (name + '.jsonl')}")


if __name__ == "__main__":
    main()
