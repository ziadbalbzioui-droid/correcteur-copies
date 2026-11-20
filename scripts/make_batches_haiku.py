"""Prépare des lots de fiches à faire rédiger par des sous-agents Claude Haiku (alternative à vLLM/Kaggle).

Chaque lot est un fichier Markdown autonome : consignes + contexte de chaque exercice (une seule fois) + fiches.
Le sous-agent rédige, pour chaque fiche, la copie ET les justifications (il connaît l'intention, il est le mieux
placé pour justifier), et écrit une liste JSON au format de data/copies_claude/ :
  [{"spec_id", "copie", "justifications": {"C1": ...}, "commentaire", "ajustement": null | "..."}]
→ importable ensuite avec importer_copies_manuelles.py.

Usage : python scripts/make_batches_haiku.py --specs data/specs_pilote.jsonl --n 1000 --taille 50
"""
import argparse
import json
import pathlib
import random
import sys
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]

CONSIGNES = """# Lot {num} — rédaction de copies d'élèves (physique-chimie, terminale)

Tu génères des données pour entraîner un correcteur automatique. Pour CHAQUE fiche ci-dessous, rédige la réponse
qu'un lycéen a écrite sur sa copie, en respectant EXACTEMENT la fiche, puis les justifications de correction.

## Règles absolues
1. Critère [VALIDÉ] : l'élément attendu est clairement présent ; un correcteur accorde les points sans hésiter.
2. Critère [RATÉ] : l'élément correct n'apparaît NULLE PART (ni barré, ni corrigé ensuite, ni sous une autre forme,
   ni comme résultat « tombé juste »). L'élève commet l'erreur indiquée naturellement, il croit avoir raison.
3. Cohérence : un résultat qui découle d'une erreur porte cette erreur (report d'erreur). Vérifie tes calculs : si
   l'élève utilise une valeur fausse, le nombre obtenu doit être celui que donne vraiment ce calcul faux.
4. Si la fiche est impossible à respecter telle quelle (ex. formule RATÉE mais résultat qui en découle VALIDÉ),
   rate le critère par OMISSION (étape ou justification absente) au lieu de l'erreur suggérée, et explique-le en
   une phrase dans le champ "ajustement". Sinon "ajustement" vaut null. La liste VALIDÉ/RATÉ est prioritaire.
5. Écriture manuscrite retranscrite : PAS de LaTeX, pas de $, pas de \\frac, pas de Markdown (**gras**, titres).
   Formules en texte simple (v = d/t, 3,0×10^8 m/s, √(2gH), Δt), virgule décimale française.
   Passages barrés notés ~~ainsi~~ (rarement ; jamais la bonne réponse d'un critère RATÉ).
6. Respecte le profil (niveau de langue, abréviations « dc », « cad », fautes d'orthographe…) et la longueur.
   Varie les tournures d'une copie à l'autre : pas de formule d'ouverture répétée (« On sait que… » partout).
6 bis. Ne recopie JAMAIS mot pour mot le texte des critères ou du corrigé (ni « Conversion des tonnes en g : »,
   ni les parenthèses de la grille) : l'élève exprime l'idée avec SES mots et sa démarche, comme sur une vraie copie.
6 ter. ANTI-RACCOURCIS (très important : le correcteur entraîné ne doit pas pouvoir deviner la note sur la forme) :
   - Le ton ne dépend PAS de la justesse : un élève qui se trompe est le plus souvent SÛR DE LUI. Les marques de doute
     (« je pense que », « il me semble », « ? ») sont RARES (au plus une copie sur dix) et peuvent aussi apparaître
     dans une copie juste. Ne les utilise jamais comme signal d'erreur.
   - La longueur ne dépend PAS du nombre de critères ratés : une copie fausse peut être longue et détaillée (erreur
     développée avec aplomb), une copie juste peut être très courte.
   - Quand un critère est RATÉ, préfère le plus souvent une erreur écrite et développée plutôt qu'un simple oubli.
   - Pas de formule finale creuse : ni « c'est bon », ni « voilà », ni « c'est ce qu'il fallait démontrer ».
   - Le style d'écriture indiqué dans la fiche peut ne pas correspondre au niveau (un élève soigné peut tout rater,
     un élève brouillon peut tout réussir) : respecte le style ET les critères, indépendamment l'un de l'autre.
7. Aucun commentaire méta dans la copie (pas de « erreur volontaire », pas de mention des critères ou de la fiche).
8. Justifications : une phrase courte par critère, qui cite ou résume ce que la copie contient réellement
   (élément présent pour un VALIDÉ, erreur ou manque précis pour un RATÉ). Commentaire : 1-2 phrases à l'élève.

## Sortie
Écris avec l'outil Write le fichier `{sortie}` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
{{"spec_id": "...", "copie": "...", "justifications": {{"C1": "...", "C2": "..."}}, "commentaire": "...", "ajustement": null}}
Toutes les fiches du lot doivent y être ({n} objets), avec une justification pour CHAQUE critère.
Si le fichier est long, tu peux l'écrire en plusieurs fois (Write puis Edit pour ajouter la suite), mais le
résultat final doit être une seule liste JSON valide. Ne réponds rien d'autre qu'un bref compte rendu à la fin
(nombre de copies écrites, nombre d'ajustements).

## Exemple de copie bien réalisée (autre sujet)
Fiche : C1 RATÉ (oublie le facteur 2 de la stœchiométrie), C2 VALIDÉ, C3 RATÉ (mauvaise masse molaire) — profil en difficulté.
Copie :
on a CA = 3,5x10^-2 mol/L
dc AT = CA x M = 3,5x10^-2 x 150 = 5,25 g/L
l'acidité totale du vin est de 5,3 g/L
"""


STYLES_SWAP = {}  # spec_id -> profil de style utilisé quand il diffère du profil de la fiche


def style_de(s, p_swap=0.2):
    """Découple le style d'écriture de la note (anti-raccourci) : dans 20 % des fiches, le style vient du côté opposé
    (copie faible rédigée proprement, copie juste rédigée de façon brouillonne). Déterministe par spec_id."""
    rng = random.Random("style|" + s["spec_id"])
    if s["cas"] in ("abandon", "hors_sujet", "juste_mal_redige") or rng.random() >= p_swap:
        return s["profil"]
    ratio = s["note_cible"] / s["note_max"] if s["note_max"] else 0
    choix = ["bon", "excellent"] if ratio < 0.5 else ["en_difficulte", "moyen"]
    st = rng.choice(choix)
    STYLES_SWAP[s["spec_id"]] = st
    return st


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--specs", default="data/specs_pilote.jsonl")
    ap.add_argument("--n", type=int, default=1000)
    ap.add_argument("--taille", type=int, default=50)
    ap.add_argument("--out", default="data/batches_haiku")
    ap.add_argument("--prefixe", default="lot", help="préfixe des fichiers de lot et de sortie (ex. nuit)")
    ap.add_argument("--exclure-suffixes", default="", help="ex. 000,001 : ignore les fiches __000/__001 (déjà au pilote)")
    ap.add_argument("--relatif", action="store_true", help="chemin de sortie relatif à la racine (exécution cloud)")
    ap.add_argument("--a-partir-de", type=int, default=0,
                    help="n'écrit que les lots de numéro >= N (ex. 90 : régénère la 2e moitié sans toucher aux lots déjà faits)")
    args = ap.parse_args()

    exercises = P.load_exercises(ROOT)
    profils = P.load_json(ROOT / "config" / "profils.json")["profils"]
    specs = P.read_jsonl(ROOT / args.specs)
    excl = tuple("__" + x for x in args.exclure_suffixes.split(",") if x)
    if excl:
        specs = [s for s in specs if not s["spec_id"].endswith(excl)]
    random.Random(42).shuffle(specs)
    specs = sorted(specs[: args.n], key=lambda s: s["spec_id"])  # regroupe par exercice → contexte partagé
    out = ROOT / args.out
    out.mkdir(parents=True, exist_ok=True)

    lots = [specs[i: i + args.taille] for i in range(0, len(specs), args.taille)]
    for s in specs:
        style_de(s)  # styles calculés pour toutes les fiches (styles_echanges.json complet même avec --a-partir-de)
    for k, lot in enumerate(lots):
        if k < args.a_partir_de:
            continue
        num = f"{k:03d}" if len(lots) > 100 else f"{k:02d}"
        sortie = f"data/copies_haiku/{args.prefixe}_{num}.json"
        cible = sortie if args.relatif else str(ROOT / sortie)  # relatif : à la racine du dépôt (cloud)
        parts = [CONSIGNES.format(num=num, sortie=cible, n=len(lot))]
        par_ex = defaultdict(list)
        for s in lot:
            par_ex[s["exercice_id"]].append(s)
        for ex_id, ss in par_ex.items():
            ex = exercises[ex_id]
            parts.append(f"\n---\n## Exercice : {ex['titre']}\nContexte et données : {ex['contexte']}\n")
            for s in ss:
                _, q = P.get_question(exercises, s["exercice_id"], s["question_id"])
                prof = profils[style_de(s)]
                mn, mx = prof["mots"]
                if "Résolution de problème" in q["enonce"]:
                    mn, mx = mn * 2, mx * 2
                if s["cas"] == "abandon":
                    mn, mx = 2, 15
                consigne = P.CONSIGNES_CAS[s["cas"]].format(alt=s.get("methode_alternative") or "")
                defauts = "; ".join(s["defauts_forme"]) or "aucun"
                parts.append(
                    f"\n### Fiche `{s['spec_id']}`\n"
                    f"Question {q['id']} ({P.fmt_pts(q['points'])} pt) : {q['enonce']}\n"
                    f"Corrigé (pour toi seulement) : {q['corrige']}\n"
                    f"Profil : {prof['style']} — longueur {mn} à {mx} mots.\n"
                    f"Situation : {consigne}\n"
                    f"Défauts de forme (sans perte de points) : {defauts}\n"
                    f"Critères :\n{P.criteres_fiche(s)}\n")
        (out / f"{args.prefixe}_{num}.md").write_text("".join(parts), encoding="utf-8")
    (ROOT / "data" / "copies_haiku").mkdir(parents=True, exist_ok=True)
    (out / "styles_echanges.json").write_text(json.dumps(STYLES_SWAP, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"Styles échangés (anti-raccourci) : {len(STYLES_SWAP)} fiches")
    tailles = [len(f.read_text()) for f in out.glob(f"{args.prefixe}_*.md")]
    print(f"{len(specs)} fiches → {len(lots)} lots dans {out} (≈ {sum(tailles) / len(lots) / 3.5:.0f} tokens d'entrée par lot)")


if __name__ == "__main__":
    main()
