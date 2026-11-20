"""Copies COMPLÈTES par élève : une fiche par (élève, exercice) + lots Markdown pour sous-agents Claude Haiku.

Pour chaque élève de data/eleves/eleves.json et chaque exercice, on tire question par question (questions textuelles)
les critères VALIDÉ/RATÉ selon le niveau θ de l'élève, ses forces/faiblesses et ses erreurs récurrentes ; certaines
questions sont laissées vides (gestion du temps, plus fréquent en fin d'exercice). Le rédacteur ne connaît PAS le niveau
de l'élève : seulement ses habitudes d'écriture et, pour chaque question, les critères imposés (anti-raccourci).

Sorties (déterministes, régénérables à l'identique) :
  data/eleves/fiches_eleves.jsonl.gz       une fiche par (élève, exercice) = vérité terrain des notes
  data/batches_haiku_eleves/eleves_XXXX.md lots à faire rédiger (non versionnés : régénérés par ce script)
Les sorties des sous-agents vont dans data/copies_eleves/eleves_XXXX.json.

Ordre des lots : tourniquet sur les exercices (les premiers lots couvrent les 60 exercices avec quelques élèves chacun),
pour qu'une génération interrompue reste équilibrée.

Usage : python3 scripts/make_batches_eleves.py [--reponses-par-lot 70]
"""
import argparse
import gzip
import json
import math
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
RESULTAT = {"calcul", "lecture", "conclusion", "unite"}
DEMARCHE = {"raisonnement", "expression", "equation"}
# logit de base par nature = profil « moyen » de config/profils.json (θ = 0)
BASE = {"connaissance": 0.7, "raisonnement": 0.5, "expression": 0.6, "calcul": 0.65, "unite": 0.55,
        "lecture": 0.7, "equation": 0.6, "conclusion": 0.55}

CONSIGNES = """# Lot {num} — copies complètes d'élèves (physique-chimie, terminale)

Tu génères des données pour entraîner un correcteur automatique. Ce lot contient UN exercice de bac et plusieurs
élèves. Pour CHAQUE élève, rédige ses réponses à toutes les questions listées, comme sur sa copie, en respectant
EXACTEMENT ses critères imposés question par question, puis une justification courte par critère.

## Règles absolues
1. Critère [VALIDÉ] : l'élément attendu est clairement présent ; un correcteur accorde les points sans hésiter.
2. Critère [RATÉ] : l'élément correct n'apparaît NULLE PART (ni barré, ni corrigé ensuite, ni sous une autre forme).
   L'élève commet l'erreur indiquée naturellement : il croit avoir raison et ne commente JAMAIS son erreur (pas de
   « je réponds de tête », « je n'ai pas utilisé le document » : il fait l'erreur, il ne la raconte pas).
3. REPORT D'ERREUR (comme au bac) : un élève réutilise SES propres résultats d'une question à l'autre. Si une question
   s'appuie sur une valeur qu'il a fausse plus haut, il réutilise sa valeur fausse. Un critère [VALIDÉ] de calcul ou de
   résultat est alors satisfait par un calcul juste mené à partir de SA valeur (le nombre diffère du corrigé) : écris
   ce calcul cohérent et ajoute "Qx.Cy" à la liste "reports_erreur". Vérifie tes calculs : un nombre obtenu à partir
   d'une valeur fausse doit être celui que donne vraiment ce calcul.
4. Si une fiche est impossible à respecter telle quelle, rate le critère par OMISSION et explique-le en une phrase dans
   "ajustement" (sinon null). Les statuts VALIDÉ/RATÉ ne changent jamais.
5. Question « NON TRAITÉE » : réponse vide "". Ne mets rien d'autre.
6. Écriture manuscrite retranscrite : PAS de LaTeX, pas de $, pas de \\frac, pas de Markdown (**gras**, titres).
   Formules en texte simple (v = d/t, √(2gH), Δt), virgule décimale française. Passages barrés notés ~~ainsi~~.
7. COHÉRENCE DE L'ÉLÈVE : d'une question à l'autre, garde exactement ses habitudes (numérotation, notation des
   puissances de 10, orthographe, accents, abréviations, longueur, structure, tics, ton). Deux élèves différents
   doivent avoir des copies nettement différentes dans la forme.
8. ANTI-RACCOURCIS : la forme ne dépend PAS de la justesse. Le ton est celui indiqué pour l'élève, sur les questions
   justes comme fausses ; un élève qui se trompe est le plus souvent sûr de lui. La longueur suit les habitudes de
   l'élève, pas le nombre de critères ratés : une réponse fausse peut être longue et développée. Préfère une erreur
   écrite et développée à un simple oubli. Pas de formule finale creuse (« c'est bon », « voilà », « résultat
   plausible »), sauf si c'est un tic explicitement indiqué pour l'élève.
9. Ne recopie jamais mot pour mot le texte des critères ou du corrigé : l'élève s'exprime avec SES mots.
10. Justifications : une phrase courte (15 mots max) par critère, qui dit ce que la réponse contient réellement.

## Sortie
Écris avec l'outil Write le fichier `{sortie}` : une liste JSON (UTF-8, valide), un objet par élève, dans l'ordre :
{{"eleve_id": "E001", "exercice_id": "{ex_id}", "reponses": {{"Q2": "...", "Q3": "..."}},
  "justifications": {{"Q2": {{"C1": "...", "C2": "..."}}, "Q3": {{"C1": "..."}}}}, "reports_erreur": [], "ajustement": null}}
Chaque objet contient TOUTES les questions listées pour l'élève (y compris les non traitées, réponse ""), et une
justification pour CHAQUE critère de chaque question. {n} objets au total. Si le fichier est long, écris-le en
plusieurs fois (Write puis Edit), mais le résultat final doit être une seule liste JSON valide. Ne réponds rien
d'autre qu'un bref compte rendu à la fin (nombre d'élèves écrits, nombre d'ajustements, nombre de reports d'erreur).
"""


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def logit(p):
    return math.log(p / (1 - p))


def pick_error(rng, q, crit, generiques, eleve):
    rec = [e["desc"] for e in eleve["erreurs_recurrentes"] if e["nature"] == crit["nature"]]
    if rec and rng.random() < 0.6:
        return rec[0]
    specifiques = [e["desc"] for e in q["erreurs"] if e["critere"] == crit["id"]]
    if specifiques and rng.random() < 0.7:
        return rng.choice(specifiques)
    return rng.choice(generiques["par_nature"][crit["nature"]])


def fiche(eleve, ex, generiques):
    rng = random.Random(f"fiche|{eleve['id']}|{ex['id']}")
    forme_du_jour = rng.gauss(0, 0.35)  # un élève a de bons et de mauvais jours
    qs = [q for q in ex["questions"] if q["textuel"]]
    out = []
    for k, q in enumerate(qs):
        pos = k / max(1, len(qs) - 1)
        p_vide = eleve["p_question_vide"] * (0.4 + 1.6 * pos)  # plus de questions vides en fin d'exercice
        natures = {c["nature"] for c in q["criteres"]}
        cas = "standard"
        if rng.random() < p_vide:
            cas = "non_traitee"
        elif natures & RESULTAT and natures & DEMARCHE and rng.random() < eleve["p_resultat_sans_justification"]:
            cas = "resultat_sans_justification"
        crits = []
        for c in q["criteres"]:
            if cas == "non_traitee":
                ok = False
            elif cas == "resultat_sans_justification":
                ok = c["nature"] in RESULTAT and rng.random() < sigmoid(logit(BASE[c["nature"]]) + eleve["theta"])
            else:
                z = (logit(BASE[c["nature"]]) + eleve["theta"] + forme_du_jour
                     + eleve["forces_faiblesses"].get(ex["discipline"], 0) + eleve["forces_faiblesses"].get(c["nature"], 0)
                     - (0.5 if any(e["nature"] == c["nature"] for e in eleve["erreurs_recurrentes"]) else 0)
                     + rng.gauss(0, 0.3))
                ok = rng.random() < sigmoid(z)
            err = None
            if not ok and cas == "standard":
                err = pick_error(rng, q, c, generiques, eleve)
            elif not ok and cas == "resultat_sans_justification":
                err = "Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale."
            crits.append({"id": c["id"], "points": c["points"], "nature": c["nature"], "attendu": c["attendu"],
                          "valide": ok, "erreur": err})
        alt = None
        if cas == "standard" and q["alternatives"] and all(c["valide"] for c in crits) and rng.random() < 0.25:
            cas, alt = "methode_alternative", rng.choice(q["alternatives"])
        out.append({"question_id": q["id"], "cas": cas, "methode_alternative": alt, "criteres": crits,
                    "note_cible": round(sum(c["points"] for c in crits if c["valide"]), 2), "note_max": q["points"]})
    return {"fiche_id": f"{eleve['id']}__{ex['id']}", "eleve_id": eleve["id"], "exercice_id": ex["id"],
            "discipline": ex["discipline"], "questions": out,
            "note_cible": round(sum(x["note_cible"] for x in out), 2), "note_max": round(sum(x["note_max"] for x in out), 2)}


def portrait(e):
    s = e["style"]
    lignes = [f"Numérotation des réponses : {s['numerotation']} ; puissances de 10 écrites {s['notation_puissances']}.",
              f"Écriture : {s['soin']} ; orthographe {s['orthographe']} ; {s['accents']} ; longueur {s['longueur']} ; "
              f"structure : {s['structure']}.",
              "Tics : " + " ; ".join(e["tics"]) + ".",
              f"Ton : {e['ton']}."]
    if e["particularites"]:
        lignes.append("Particularités : " + " ; ".join(e["particularites"]) + ".")
    return "\n".join(lignes)


def question_fiche(fq):
    if fq["cas"] == "non_traitee":
        return "NON TRAITÉE (réponse vide)."
    entete = ""
    if fq["cas"] == "resultat_sans_justification":
        entete = "Situation : l'élève donne le(s) résultat(s) sans démarche ni justification.\n"
    elif fq["cas"] == "methode_alternative":
        entete = f"Situation : tout est juste, mais par une autre méthode que le corrigé : {fq['methode_alternative']}\n"
    return entete + P.criteres_fiche(fq)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reponses-par-lot", type=int, default=70, help="taille cible d'un lot en nombre de réponses")
    ap.add_argument("--out", default="data/batches_haiku_eleves")
    a = ap.parse_args()
    exercises = P.load_exercises(ROOT)
    generiques = P.load_json(ROOT / "config" / "erreurs_generiques.json")
    eleves = json.load(open(ROOT / "data" / "eleves" / "eleves.json", encoding="utf-8"))

    fiches = [fiche(e, ex, generiques) for ex in exercises.values() for e in eleves]
    contenu = "".join(json.dumps(fi, ensure_ascii=False) + "\n" for fi in fiches)
    chemin = ROOT / "data" / "eleves" / "fiches_eleves.jsonl.gz"
    ancien = gzip.open(chemin, "rt", encoding="utf-8").read() if chemin.exists() else None
    if ancien != contenu:  # n'écrit que si le contenu change (le gzip contient une date : sinon faux « modifié » dans git)
        with gzip.GzipFile(chemin, "wb", mtime=0) as f:
            f.write(contenu.encode("utf-8"))
        print("fiches_eleves.jsonl.gz " + ("créé" if ancien is None else "MODIFIÉ (les fiches ont changé !)"))
    par_cle = {fi["fiche_id"]: fi for fi in fiches}

    # découpage : par exercice, groupes d'élèves de taille adaptée au nombre de questions ; puis tourniquet
    groupes_par_ex = []
    for ex in exercises.values():
        nq = sum(q["textuel"] for q in ex["questions"])
        k = max(3, min(12, round(a.reponses_par_lot / max(nq, 1))))
        groupes_par_ex.append([(ex, eleves[i: i + k]) for i in range(0, len(eleves), k)])
    lots = []
    for r in range(max(len(g) for g in groupes_par_ex)):
        lots += [g[r] for g in groupes_par_ex if r < len(g)]

    out = ROOT / a.out
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("eleves_*.md"):
        old.unlink()
    (ROOT / "data" / "copies_eleves").mkdir(parents=True, exist_ok=True)
    tailles = []
    for n, (ex, groupe) in enumerate(lots):
        num = f"{n:04d}"
        parts = [CONSIGNES.format(num=num, sortie=f"data/copies_eleves/eleves_{num}.json", ex_id=ex["id"], n=len(groupe))]
        parts.append(f"\n---\n## Exercice : {ex['titre']}\nContexte et données : {ex['contexte']}\n\n### Questions (corrigé pour toi seulement)\n")
        for q in ex["questions"]:
            if q["textuel"]:
                parts.append(f"- {q['id']} ({P.fmt_pts(q['points'])} pt) : {q['enonce']}\n  Corrigé : {q['corrige']}\n")
        for e in groupe:
            fi = par_cle[f"{e['id']}__{ex['id']}"]
            parts.append(f"\n---\n## Élève {e['id']}\n{portrait(e)}\n")
            for fq in fi["questions"]:
                parts.append(f"\n#### {e['id']} — {fq['question_id']}\n{question_fiche(fq)}\n")
        txt = "".join(parts)
        tailles.append(len(txt))
        (out / f"eleves_{num}.md").write_text(txt, encoding="utf-8")

    notes = [fi["note_cible"] / fi["note_max"] for fi in fiches if fi["note_max"]]
    print(f"{len(eleves)} élèves × {len(exercises)} exercices = {len(fiches)} copies complètes → {len(lots)} lots dans {out}")
    print(f"≈ {sum(tailles) / len(tailles) / 3.5:.0f} tokens d'entrée par lot (max {max(tailles) / 3.5:.0f})")
    print("Répartition de la note relative par exercice :")
    for b in range(5):
        c = sum(1 for x in notes if min(4, math.floor(5 * x)) == b)
        print(f"  [{b * 20:3d} %–{(b + 1) * 20:3d} %] {'█' * round(60 * c / len(notes))} {c}")
    vides = sum(fq["cas"] == "non_traitee" for fi in fiches for fq in fi["questions"])
    tot = sum(len(fi["questions"]) for fi in fiches)
    print(f"Réponses : {tot} dont {vides} non traitées ({vides / tot:.1%})")


if __name__ == "__main__":
    main()
