"""Crée une population d'élèves fictifs (data/eleves/eleves.json), chacun avec un niveau, des forces/faiblesses et
des habitudes d'écriture STABLES, pour générer ensuite une copie complète par élève et par exercice.

Principes :
- le niveau est continu (θ) et module la probabilité de valider chaque critère, avec des forces/faiblesses par
  discipline (physique/chimie) et par nature de critère (calcul, raisonnement…) ;
- les habitudes d'écriture (soin, numérotation, abréviations, longueur, tics…) sont tirées en grande partie
  INDÉPENDAMMENT du niveau (anti-raccourci par construction) ; seuls l'orthographe et la gestion du temps gardent un
  lien modéré avec le niveau, comme dans la réalité ;
- chaque élève a 1 ou 2 erreurs récurrentes, réutilisées d'un exercice à l'autre (cohérence de l'élève).
Déterministe (graine fixe).

Usage : python3 scripts/make_eleves.py [--n 200]
"""
import argparse
import collections
import json
import math
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parents[1]

NIVEAUX = [  # (étiquette, θ min, θ max, proportion)
    ("en grande difficulté", -2.2, -1.4, 0.10),
    ("faible", -1.4, -0.6, 0.18),
    ("moyen", -0.6, 0.2, 0.30),
    ("bon", 0.2, 1.0, 0.24),
    ("très bon", 1.0, 1.7, 0.12),
    ("excellent", 1.7, 2.4, 0.06),
]
NATURES = ["connaissance", "raisonnement", "expression", "calcul", "unite", "lecture", "equation", "conclusion"]
ERREURS_RECURRENTES = [  # (nature de critère concernée, description)
    ("unite", "Oublie très souvent l'unité du résultat final."),
    ("unite", "Oublie les conversions (mL → L, min → s, km → m, kWh → J)."),
    ("calcul", "Se trompe dans les puissances de 10 à la calculatrice."),
    ("calcul", "Recopie tous les chiffres de la calculatrice (6-7 chiffres significatifs)."),
    ("expression", "Inverse les rapports dans les expressions littérales (a/b au lieu de b/a)."),
    ("expression", "Passe directement aux valeurs numériques sans expression littérale."),
    ("raisonnement", "Affirme sans justifier : conclusions données sans argument."),
    ("lecture", "Lit les graphiques trop vite (mauvaise graduation, mauvaise courbe)."),
    ("equation", "N'équilibre pas les charges dans les demi-équations."),
    ("conclusion", "Ne compare pas le résultat à la valeur de référence demandée."),
    ("connaissance", "Confond des notions voisines (masse / quantité de matière, vitesse / accélération, énergie / puissance)."),
]
STYLES = {
    "soin": ["très soigné (phrases complètes, tout est aligné et propre)", "soigné", "ordinaire",
             "brouillon (calculs en vrac, flèches, phrases inachevées)"],
    "orthographe": ["impeccable", "quelques fautes", "nombreuses fautes d'accord et d'orthographe",
                    "très fautive, phonétique par endroits"],
    "accents": ["met les accents", "met les accents", "met les accents", "oublie la plupart des accents"],
    "longueur": ["très concis (le strict minimum)", "concis", "normal", "développé", "bavard (redit les choses, ajoute du cours)"],
    "numerotation": ["1) 2) 3)", "Q1. Q2. Q3.", "1. 2. 3.", "1- 2- 3-", "Question 1 : / Question 2 :", "1.a / 1.b (numérotation du sujet)"],
    "notation_puissances": ["3,2×10^-2", "3,2.10^-2", "3,2 x 10^-2", "3,2E-2 (notation calculatrice)"],
    "structure": ["phrases rédigées", "phrases courtes puis calcul", "calculs posés ligne par ligne, peu de phrases",
                  "tirets et listes", "flèches et symboles (⇒, donc → ∴, =>)"],
}
TICS = [
    "recopie le début de la question avant de répondre",
    "écrit « Rép : » ou « R : » devant les résultats",
    "souligne ses résultats en les écrivant entre deux traits (_résultat_)",
    "écrit « Conclusion : » à la fin de chaque question",
    "met « d'après le doc » ou « d'après l'énoncé » avant chaque donnée",
    "écrit les formules d'abord en toutes lettres puis en symboles",
    "utilise beaucoup d'abréviations (dc, cad, pcq, qqch, tjrs, env)",
    "rature souvent (passages barrés ~~ainsi~~), y compris sur des réponses justes",
    "écrit à la première personne (« je calcule », « j'utilise »)",
    "écrit au « on » (« on calcule », « on sait que »)",
    "utilise le « nous » (« nous avons »)",
    "met des parenthèses explicatives (c'est-à-dire …)",
    "arrondit tôt dans les calculs intermédiaires",
    "écrit les unités entre crochets [m/s]",
    "donne les résultats sans phrase, juste « x = valeur »",
    "commence souvent par une phrase de cours générale",
]
PARTICULARITES = [
    (0.05, "élève dyslexique : inversions de lettres, mots coupés, orthographe phonétique (le fond n'en dépend pas)"),
    (0.05, "élève allophone (français langue seconde) : syntaxe parfois maladroite, prépositions approximatives"),
    (0.04, "élève très lent : laisse souvent les dernières questions d'un exercice vides"),
    (0.04, "élève qui travaille au brouillon et ne recopie que les résultats"),
]


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def tirer_niveau(rng):
    r, acc = rng.random(), 0.0
    for lab, lo, hi, p in NIVEAUX:
        acc += p
        if r <= acc:
            return lab, round(rng.uniform(lo, hi), 2)
    lab, lo, hi, _ = NIVEAUX[-1]
    return lab, round(rng.uniform(lo, hi), 2)


def choix_correle(rng, options, theta, force):
    """Choix dans une liste ordonnée (du meilleur au pire), légèrement tiré par le niveau (force 0 = indépendant)."""
    n = len(options)
    centre = (n - 1) * sigmoid(-force * theta - 0.7)  # θ élevé → début de liste (décalé : la majorité écrit correctement)
    poids = [math.exp(-((i - centre) ** 2) / 2.0) for i in range(n)]
    return rng.choices(options, weights=poids)[0]


def make_eleve(i, rng):
    niveau, theta = tirer_niveau(rng)
    forces = {}
    disc = rng.choice(["physique", "chimie", None, None])
    if disc:
        forces[disc] = round(rng.choice([-1, 1]) * rng.uniform(0.4, 0.9), 2)
    for nat in rng.sample(NATURES, rng.choice([1, 2])):
        forces[nat] = round(rng.choice([-1, 1]) * rng.uniform(0.4, 1.0), 2)
    erreurs = [{"nature": n, "desc": d} for n, d in rng.sample(ERREURS_RECURRENTES, rng.choice([1, 1, 2]))]
    style = {
        "soin": rng.choice(STYLES["soin"]),                                           # indépendant du niveau
        "orthographe": choix_correle(rng, STYLES["orthographe"], theta, 0.8),          # lien modéré
        "accents": rng.choice(STYLES["accents"]),
        "longueur": rng.choice(STYLES["longueur"]),                                   # indépendant du niveau
        "numerotation": rng.choice(STYLES["numerotation"]),
        "notation_puissances": rng.choice(STYLES["notation_puissances"]),
        "structure": rng.choice(STYLES["structure"]),
    }
    tics = rng.sample(TICS, rng.choice([1, 2, 2, 3]))
    if "écrit à la première personne (« je calcule », « j'utilise »)" in tics:
        tics = [t for t in tics if "« on »" not in t and "« nous »" not in t]
    particularites = [d for p, d in PARTICULARITES if rng.random() < p]
    ton = "hésitant (« je pense », « il me semble »), y compris quand il a juste" if rng.random() < 0.10 else "assuré"
    # gestion du temps : probabilité de laisser une question vide (plus forte en fin d'exercice), lien modéré au niveau
    p_vide = round(min(0.35, max(0.0, 0.08 - 0.04 * theta + rng.uniform(-0.03, 0.05)
                       + (0.12 if any("lent" in p for p in particularites) else 0))), 3)
    p_sans_justif = round(rng.uniform(0.0, 0.15), 3)  # habitude de donner le résultat sans démarche
    return {
        "id": f"E{i:03d}", "niveau": niveau, "theta": theta, "forces_faiblesses": forces,
        "erreurs_recurrentes": erreurs, "style": style, "tics": tics, "particularites": particularites,
        "ton": ton, "p_question_vide": p_vide, "p_resultat_sans_justification": p_sans_justif,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--seed", default="eleves-v1")
    a = ap.parse_args()
    eleves = [make_eleve(i, random.Random(f"{a.seed}|{i}")) for i in range(1, a.n + 1)]
    out = ROOT / "data" / "eleves"
    out.mkdir(parents=True, exist_ok=True)
    (out / "eleves.json").write_text(json.dumps(eleves, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(eleves)} élèves → {out / 'eleves.json'}")
    for k in ("niveau", "ton"):
        print(f"  {k} :", dict(collections.Counter(e[k] for e in eleves)))
    for k in ("soin", "orthographe", "longueur"):
        print(f"  {k} :", dict(collections.Counter(e["style"][k].split(" (")[0] for e in eleves)))
    print("  particularités :", sum(bool(e["particularites"]) for e in eleves), "élèves")
    # contrôle anti-raccourci : le soin ne doit pas dépendre du niveau
    par_soin = collections.defaultdict(list)
    for e in eleves:
        par_soin[e["style"]["soin"].split(" (")[0]].append(e["theta"])
    print("  θ moyen par soin :", {k: round(sum(v) / len(v), 2) for k, v in par_soin.items()})


if __name__ == "__main__":
    main()
