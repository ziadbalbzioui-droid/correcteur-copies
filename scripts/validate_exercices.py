"""Vérifie la cohérence des fichiers data/exercices/*.json.

Contrôles :
- champs obligatoires présents ;
- somme des points des critères == points de la question ;
- somme des points des questions == points_total de l'exercice ;
- points multiples de 0,25 ;
- natures de critères connues ;
- chaque erreur cible un critère existant.

Usage : python scripts/validate_exercices.py
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
NATURES = set(json.loads((ROOT / "config" / "erreurs_generiques.json").read_text(encoding="utf-8"))["par_nature"].keys())
EPS = 1e-9


def check(path: pathlib.Path) -> list[str]:
    pb = []
    ex = json.loads(path.read_text(encoding="utf-8"))
    for k in ("id", "titre", "source", "discipline", "theme", "points_total", "contexte", "questions"):
        if k not in ex:
            pb.append(f"champ manquant : {k}")
    if ex.get("id") != path.stem:
        pb.append(f"id '{ex.get('id')}' != nom de fichier '{path.stem}'")
    total = 0.0
    seen = set()
    for q in ex.get("questions", []):
        qid = q.get("id")
        if qid in seen:
            pb.append(f"{qid} : identifiant dupliqué")
        seen.add(qid)
        for k in ("enonce", "points", "textuel", "corrige", "criteres", "erreurs", "tolerances", "alternatives"):
            if k not in q:
                pb.append(f"{qid} : champ manquant {k}")
        total += q.get("points", 0)
        if abs(q.get("points", 0) * 4 - round(q.get("points", 0) * 4)) > EPS:
            pb.append(f"{qid} : points non multiples de 0,25")
        s = sum(c["points"] for c in q.get("criteres", []))
        if abs(s - q.get("points", 0)) > EPS:
            pb.append(f"{qid} : somme critères {s} != points question {q.get('points')}")
        cids = {c["id"] for c in q.get("criteres", [])}
        for c in q.get("criteres", []):
            if c.get("nature") not in NATURES:
                pb.append(f"{qid}/{c['id']} : nature inconnue '{c.get('nature')}'")
        for e in q.get("erreurs", []):
            if e.get("critere") not in cids:
                pb.append(f"{qid} : erreur ciblant un critère inexistant '{e.get('critere')}'")
        if q.get("textuel") and not q.get("erreurs"):
            pb.append(f"{qid} : question textuelle sans erreur spécifique")
    if abs(total - ex.get("points_total", 0)) > EPS:
        pb.append(f"somme questions {total} != points_total {ex.get('points_total')}")
    return pb


def main() -> int:
    files = sorted((ROOT / "data" / "exercices").glob("*.json"))
    n_err = 0
    n_q = n_qt = n_c = 0
    for f in files:
        pb = check(f)
        ex = json.loads(f.read_text(encoding="utf-8"))
        qs = ex["questions"]
        n_q += len(qs)
        n_qt += sum(1 for q in qs if q["textuel"])
        n_c += sum(len(q["criteres"]) for q in qs if q["textuel"])
        status = "OK " if not pb else "ERR"
        print(f"[{status}] {f.stem:50s} {len(qs):2d} questions ({sum(1 for q in qs if q['textuel'])} textuelles)")
        for p in pb:
            print("       -", p)
        n_err += len(pb)
    print(f"\n{len(files)} exercices, {n_q} questions dont {n_qt} textuelles, {n_c} critères ; {n_err} problème(s).")
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
