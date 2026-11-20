"""Produit data/grilles_recap.md : toutes les grilles en un document lisible, pour validation humaine.

Usage : python scripts/recap_grilles.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main():
    exercises = P.load_exercises(ROOT)
    L = ["# Grilles de notation — à valider", "",
         "Pour chaque question, vérifier : le corrigé est-il juste ? les critères couvrent-ils tout le barème ?",
         "les erreurs proposées sont-elles réalistes ? Cocher la case quand c'est validé ; corriger directement",
         "le fichier data/exercices/<id>.json sinon, puis relancer `python scripts/validate_exercices.py`.", ""]
    for ex in exercises.values():
        L += [f"## {ex['titre']} ({P.fmt_pts(ex['points_total'])} pts) — `{ex['id']}`", f"*{ex['source']}* — {ex['discipline']}, {ex['theme']}", "",
              f"**Contexte** : {ex['contexte']}", ""]
        for q in ex["questions"]:
            flag = "" if q["textuel"] else " — *non textuelle, exclue de la génération*"
            L += [f"### {q['id']} ({P.fmt_pts(q['points'])} pt){flag}", f"**Énoncé** : {q['enonce']}", "",
                  f"**Corrigé** : {q['corrige']}", "", "| Critère | Pts | Nature | Attendu |", "|---|---|---|---|"]
            L += [f"| {c['id']} | {P.fmt_pts(c['points'])} | {c['nature']} | {c['attendu']} |" for c in q["criteres"]]
            if q["erreurs"]:
                L += ["", "Erreurs typiques : " + " ; ".join(f"[{e['critere']}] {e['desc']}" for e in q["erreurs"])]
            if q["tolerances"]:
                L += ["", "Tolérances : " + " ; ".join(q["tolerances"])]
            if q["alternatives"]:
                L += ["", "Méthodes alternatives : " + " ; ".join(q["alternatives"])]
            L += ["", "- [ ] grille validée", ""]
    out = ROOT / "data" / "grilles_recap.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"→ {out}")


if __name__ == "__main__":
    main()
