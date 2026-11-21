"""Convertit les transcriptions au format compact (data/exercices_src/*.ex) en JSON d'exercice (data/exercices/*.json).

Format :
  @id: slug                      (= nom du fichier)
  @titre: …   @source: …   @discipline: physique|chimie   @theme: …
  @contexte: … (une ligne ; données de l'énoncé)
  ## Q1 0.75            (ajouter « N » après les points si la réponse se fait sur l'annexe : non textuelle)
  E: énoncé
  R: corrigé
  C 0.5 calcul: attendu          (critère ; identifiants C1, C2… attribués dans l'ordre)
  X 1: erreur typique ciblant le critère C1
  T: tolérance        A: méthode alternative
points_total = somme des points des questions.
Usage : python3 scripts/compact_vers_json.py [fichiers .ex]   (par défaut : tous)
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def convertir(path):
    ex, q = {"questions": []}, None
    for brut in path.read_text(encoding="utf-8").splitlines():
        l = brut.strip()
        if not l or l.startswith("#!"):
            continue
        if l.startswith("@"):
            k, v = l[1:].split(":", 1)
            ex[k.strip()] = v.strip()
        elif l.startswith("## "):
            parts = l[3:].split()
            q = {"id": parts[0], "points": float(parts[1]), "textuel": not (len(parts) > 2 and parts[2] == "N"),
                 "enonce": "", "corrige": "", "criteres": [], "erreurs": [], "tolerances": [], "alternatives": []}
            ex["questions"].append(q)
        elif l[:2] == "E:":
            q["enonce"] = l[2:].strip()
        elif l[:2] == "R:":
            q["corrige"] = l[2:].strip()
        elif l[:2] == "C ":
            tete, attendu = l[2:].split(":", 1)
            pts, nature = tete.split()
            q["criteres"].append({"id": f"C{len(q['criteres']) + 1}", "points": float(pts), "nature": nature,
                                  "attendu": attendu.strip()})
        elif l[:2] == "X ":
            num, desc = l[2:].split(":", 1)
            q["erreurs"].append({"critere": f"C{num.strip()}", "desc": desc.strip()})
        elif l[:2] == "T:":
            q["tolerances"].append(l[2:].strip())
        elif l[:2] == "A:":
            q["alternatives"].append(l[2:].strip())
        else:
            raise ValueError(f"{path.name} : ligne non reconnue : {l[:60]}")
    ex["points_total"] = round(sum(x["points"] for x in ex["questions"]), 2)
    ordre = ["id", "titre", "source", "discipline", "theme", "points_total", "contexte", "questions"]
    return {k: ex[k] for k in ordre if k in ex}


def main():
    fichiers = [pathlib.Path(f) for f in sys.argv[1:]] or sorted((ROOT / "data" / "exercices_src").glob("*.ex"))
    for f in fichiers:
        ex = convertir(f)
        (ROOT / "data" / "exercices" / f"{ex['id']}.json").write_text(json.dumps(ex, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{ex['id']} : {len(ex['questions'])} questions, {ex['points_total']} pts")


if __name__ == "__main__":
    main()
