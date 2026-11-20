"""Sélectionne UNE fiche par exercice (en variant les cas et les profils) et l'affiche de façon lisible.

Sert à rédiger un échantillon de copies « à la main » (ou par Claude) : data/specs_echantillon.jsonl.
Usage : python scripts/echantillon_par_exercice.py [--exercices id1,id2] [--out ...]
"""
import argparse
import itertools
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
ROTATION = ["standard", "standard", "juste_mal_redige", "standard", "resultat_sans_justification", "standard",
            "parfait", "standard", "hors_sujet", "standard", "methode_alternative", "standard", "abandon", "standard"]
PROFILS = ["en_difficulte", "moyen", "bon", "excellent"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exercices", default=None)
    ap.add_argument("--out", default=str(ROOT / "data" / "specs_echantillon.jsonl"))
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()
    exercises = P.load_exercises(ROOT)
    profils = P.load_json(ROOT / "config" / "profils.json")
    specs = P.read_jsonl(ROOT / "data" / "specs.jsonl")
    keep = args.exercices.split(",") if args.exercices else list(exercises)
    by_ex = {}
    for s in specs:
        by_ex.setdefault(s["exercice_id"], []).append(s)

    chosen = []
    rot, prof_cycle = itertools.cycle(ROTATION), itertools.cycle(PROFILS)
    for ex_id in keep:
        pool = by_ex.get(ex_id, [])
        cas = next(rot)
        prof = next(prof_cycle)
        cands = [s for s in pool if s["cas"] == cas] or [s for s in pool if s["cas"] == "standard"]
        if cas == "standard":
            partiels = [s for s in cands if 0 < s["note_cible"] < s["note_max"]]
            cands = partiels or cands
            cands = [s for s in cands if s["profil"] == prof] or cands
        # préférer les questions riches (plus de critères)
        cands.sort(key=lambda s: (-len(s["criteres"]), s["spec_id"]))
        chosen.append(cands[0])

    P.write_jsonl(args.out, chosen)
    if args.quiet:
        print(f"{len(chosen)} fiches → {args.out}")
        return
    for s in chosen:
        ex, q = P.get_question(exercises, s["exercice_id"], s["question_id"])
        prof = profils["profils"][s["profil"]]
        print(f"\n######## {s['spec_id']} | {s['profil']} | {s['cas']} | note {P.fmt_pts(s['note_cible'])}/{P.fmt_pts(s['note_max'])}"
              f" | mots {prof['mots']}")
        print("Q :", q["enonce"])
        print("Corrigé :", q["corrige"])
        print(P.criteres_fiche(s))
        if s["defauts_forme"]:
            print("Défauts :", " | ".join(s["defauts_forme"]))
        if s["methode_alternative"]:
            print("Méthode alternative :", s["methode_alternative"])


if __name__ == "__main__":
    main()
