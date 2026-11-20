"""Convertit des copies rédigées à la main (ou par Claude) au format du pipeline.

Entrée : un ou plusieurs fichiers JSON (liste de {spec_id, copie, justifications: {C1: ...}, commentaire})
Sortie : <out>/copies.jsonl et <out>/justifs.jsonl (fusion par spec_id), utilisables par qc.py et build_dataset.py.

Usage : python scripts/importer_copies_manuelles.py data/copies_claude/lot*.json --out data/generated_claude
"""
import argparse
import json
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lots", nargs="+")
    ap.add_argument("--out", default=str(ROOT / "data" / "generated_claude"))
    args = ap.parse_args()
    out = pathlib.Path(args.out)
    cfg = P.load_json(ROOT / "config" / "generation.json")
    # Fiches : jeu courant + échantillons (une fiche d'échantillon peut ne plus exister dans specs.jsonl
    # si copies_par_question a changé) + fiches déjà importées.
    specs = {}
    for f in [ROOT / "data" / "specs.jsonl", *sorted((ROOT / "data").glob("specs_echantillon*.jsonl")), out / "specs.jsonl"]:
        specs.update({s["spec_id"]: s for s in P.read_jsonl(f)})
    imported_specs = {s["spec_id"]: s for s in P.read_jsonl(out / "specs.jsonl")}

    copies = {r["spec_id"]: r for r in P.read_jsonl(out / "copies.jsonl")}
    justifs = {r["spec_id"]: r for r in P.read_jsonl(out / "justifs.jsonl")}
    n = 0
    for lot in args.lots:
        for item in json.loads(pathlib.Path(lot).read_text(encoding="utf-8")):
            sid = item["spec_id"]
            s = specs.get(sid)
            if not s:
                print(f"  ! fiche inconnue : {sid}")
                continue
            manquants = [c["id"] for c in s["criteres"] if c["id"] not in item["justifications"]]
            if manquants:
                print(f"  ! {sid} : justification manquante pour {manquants}")
                continue
            copie = item["copie"].strip()
            copies[sid] = {"spec_id": sid, "modele": "claude (rédaction manuelle)", "sortie_brute": copie, "copie": copie,
                           "copie_ocr": P.add_ocr_noise(copie, cfg["bruit_ocr"]["cer"], random.Random("ocr|" + sid))}
            sortie = {"criteres": [{"id": c["id"], "points": c["points"] if c["valide"] else 0,
                                    "justification": item["justifications"][c["id"]]} for c in s["criteres"]],
                      "commentaire": item["commentaire"]}
            justifs[sid] = {"spec_id": sid, "modele": "claude (rédaction manuelle)", "sortie_brute": json.dumps(sortie, ensure_ascii=False)}
            imported_specs[sid] = s
            n += 1
    P.write_jsonl(out / "specs.jsonl", imported_specs.values())
    P.write_jsonl(out / "copies.jsonl", copies.values())
    P.write_jsonl(out / "justifs.jsonl", justifs.values())
    print(f"{n} copies importées → {out} (total {len(copies)})")


if __name__ == "__main__":
    main()
