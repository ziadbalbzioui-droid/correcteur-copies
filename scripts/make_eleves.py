"""Population d'élèves fictifs de terminale spécialité physique-chimie (data/eleves/eleves.json), version 2.

Objectif : une population REPRÉSENTATIVE (distribution des notes calée sur les statistiques nationales) et
RÉALISTE (profils de compétences par chapitre, erreurs typiques selon le niveau, écriture modérément liée au niveau).
Toutes les hypothèses et leurs sources sont dans data/eleves/HYPOTHESES.md.

Modèle (type « théorie de réponse à l'item ») utilisé ensuite par make_batches_eleves.py :
  P(critère validé) = σ( c + base[nature] + θ + maîtrise[chapitre] + aptitude[nature] − difficulté[question]
                         + forme du jour + fil de l'exercice + bruit )
- θ ~ N(0, 1) : niveau général ; maîtrise par chapitre ~ N(0, 0,5) (on peut être bon en mécanique et ne pas avoir
  révisé le nucléaire) ; aptitude par nature de critère ~ N(0, 0,3).
- Écriture : chaque trait est tiré d'une variable latente corrélée à θ avec un coefficient ρ choisi (orthographe 0,35,
  longueur 0,30, soin 0,15, numérotation/notations 0) : lien réaliste mais faible, avec beaucoup de contre-exemples.
Déterministe (graine fixe).

Usage : python3 scripts/make_eleves.py [--n 200]
"""
import argparse
import collections
import json
import math
import pathlib
import random
import statistics as st

ROOT = pathlib.Path(__file__).resolve().parents[1]

CHAPITRES = ["acide_base_titrage", "oxydoreduction", "cinetique_equilibre", "organique_spectro", "mecanique",
             "fluides", "thermo_energie", "ondes", "quantique_nucleaire", "electricite", "python_mesure"]
NATURES = ["connaissance", "raisonnement", "expression", "calcul", "unite", "lecture", "equation", "conclusion"]
NIVEAUX = [(-1.28, "en grande difficulté"), (-0.52, "fragile"), (0.25, "moyen"), (0.84, "assez bon"),
           (1.41, "bon"), (99, "très bon")]  # bornes = quantiles 10/30/60/80/92 % de N(0,1)

# Erreurs récurrentes : les élèves faibles ont surtout des erreurs de NOTIONS, les bons surtout des ÉTOURDERIES.
ERREURS_NOTIONS = [
    ("connaissance", "Confond des notions voisines (masse / quantité de matière, vitesse / accélération, énergie / puissance)."),
    ("expression", "Inverse les rapports dans les expressions littérales (a/b au lieu de b/a)."),
    ("expression", "Passe directement aux valeurs numériques sans expression littérale."),
    ("raisonnement", "Affirme sans justifier : conclusions données sans argument."),
    ("raisonnement", "Récite le cours au lieu de l'appliquer à la situation de l'exercice."),
    ("equation", "N'équilibre pas les charges dans les demi-équations."),
    ("lecture", "N'exploite pas les documents : répond sans s'appuyer sur les données fournies."),
    ("conclusion", "Ne compare pas le résultat à la valeur de référence demandée."),
    ("unite", "Oublie très souvent l'unité du résultat final."),
]
ERREURS_ETOURDERIES = [
    ("calcul", "Arrondit trop tôt dans les calculs intermédiaires."),
    ("calcul", "Se trompe parfois dans les puissances de 10 à la calculatrice."),
    ("calcul", "Recopie tous les chiffres de la calculatrice (6-7 chiffres significatifs)."),
    ("unite", "Oublie les conversions (mL → L, min → s, km → m, kWh → J)."),
    ("lecture", "Lit les graphiques trop vite (mauvaise graduation)."),
    ("conclusion", "Répond à côté de la question exacte posée (bonne démarche, conclusion incomplète)."),
]
# Styles : listes ORDONNÉES du « meilleur » au « moins bon » quand une corrélation avec θ est modélisée.
STYLES_CORRELES = {  # trait: (options ordonnées, ρ avec θ)
    "orthographe": (["impeccable", "quelques fautes", "nombreuses fautes d'accord et d'orthographe",
                     "très fautive, phonétique par endroits"], 0.35),
    "longueur": (["développé", "normal", "concis", "très concis (le strict minimum)"], 0.30),
    "soin": (["très soigné (phrases complètes, tout est aligné)", "soigné", "ordinaire",
              "brouillon (calculs en vrac, flèches, phrases inachevées)"], 0.15),
}
QUANTILES_STYLE = {  # proportions de chaque option dans la population (hypothèses, voir HYPOTHESES.md)
    "orthographe": [0.22, 0.40, 0.30, 0.08],
    "longueur": [0.22, 0.38, 0.28, 0.12],
    "soin": [0.15, 0.30, 0.35, 0.20],
}
STYLES_LIBRES = {  # indépendants du niveau
    "numerotation": ["1) 2) 3)", "Q1. Q2. Q3.", "1. 2. 3.", "1- 2- 3-", "Question 1 : / Question 2 :", "numérotation du sujet (1.1, 1.2…)"],
    "notation_puissances": ["3,2×10^-2", "3,2.10^-2", "3,2 x 10^-2", "3,2×10-2 (exposant écrit sur la ligne)"],
    "structure": ["phrases rédigées", "phrases courtes puis calcul", "calculs posés ligne par ligne, peu de phrases",
                  "tirets et listes", "flèches et symboles (⇒, =>)"],
}
TICS = [  # habitudes réelles de copies de physique-chimie en France
    "écrit « AN : » avant chaque application numérique",
    "écrit « Données : » et recopie les valeurs utiles avant de calculer",
    "enchaîne avec « or », « d'où », « soit »",
    "cite les documents (« d'après le doc 2 », « cf. document 1 »)",
    "écrit « On sait que » ou « On a » en début de réponse",
    "écrit à la première personne (« je calcule », « j'utilise »)",
    "utilise le « nous » (« nous avons »)",
    "écrit « Conclusion : » ou « Donc » devant la phrase finale",
    "utilise « ≈ » pour tous les résultats numériques",
    "utilise des abréviations (dc, cad, pcq, qqch, tjrs, env)",
    "rature souvent (passages barrés ~~ainsi~~), y compris sur des réponses justes",
    "recopie le début de la question avant de répondre",
    "écrit « Rép : » ou « R : » devant les résultats",
    "donne les résultats sous la forme « x = valeur » sans phrase",
    "met des parenthèses explicatives (c'est-à-dire …)",
]
PARTICULARITES = [  # (probabilité, description, visible dans l'écriture ?)
    (0.07, "dyslexique : inversions de lettres, orthographe phonétique, mots coupés (le fond n'en dépend pas)", True),
    (0.03, "allophone (français langue seconde) : syntaxe parfois maladroite, prépositions approximatives", True),
    (0.03, "travaille au brouillon et ne recopie souvent que les résultats", True),
    (0.04, "lent : laisse plus souvent les dernières questions vides", False),
]


def niveau_label(theta):
    return next(lab for borne, lab in NIVEAUX if theta < borne)


def style_correle(rng, theta, options, rho, props):
    """Variable latente z = ρθ + √(1−ρ²)ε, découpée selon les proportions voulues (z élevé → début de liste)."""
    z = rho * theta + math.sqrt(1 - rho ** 2) * rng.gauss(0, 1)
    seuils, acc = [], 0.0
    for p in props[:-1]:
        acc += p
        seuils.append(st.NormalDist().inv_cdf(1 - acc))  # seuils décroissants
    for opt, s in zip(options, seuils):
        if z >= s:
            return opt
    return options[-1]


def make_eleve(i, rng):
    theta = round(rng.gauss(0, 1), 3)
    maitrise = {c: round(rng.gauss(0, 0.5), 2) for c in CHAPITRES}
    aptitudes = {n: round(rng.gauss(0, 0.3), 2) for n in NATURES}
    n_err = 2 if theta < -0.5 else rng.choice([1, 2]) if theta < 0.8 else 1
    pool = ERREURS_ETOURDERIES if rng.random() < 1 / (1 + math.exp(-1.5 * theta)) else ERREURS_NOTIONS
    erreurs = [{"nature": n, "desc": d} for n, d in rng.sample(pool, n_err)]
    style = {k: style_correle(rng, theta, opts, rho, QUANTILES_STYLE[k]) for k, (opts, rho) in STYLES_CORRELES.items()}
    style["accents"] = "oublie la plupart des accents" if rng.random() < 0.15 else "met les accents"
    style.update({k: rng.choice(v) for k, v in STYLES_LIBRES.items()})
    tics = rng.sample(TICS, rng.choice([1, 2, 2, 3]))
    if any("première personne" in t for t in tics):
        tics = [t for t in tics if "« nous »" not in t]
    particularites = [(d, vis) for p, d, vis in PARTICULARITES if rng.random() < p]
    lent = any(not vis for _, vis in particularites)
    return {
        "id": f"E{i:03d}", "niveau": niveau_label(theta), "theta": theta,
        "maitrise_chapitres": maitrise, "aptitudes": aptitudes, "erreurs_recurrentes": erreurs,
        "style": style, "tics": tics,
        "particularites": [d for d, _ in particularites],
        "particularites_ecriture": [d for d, vis in particularites if vis],
        "ton": "hésitant (« je pense », « il me semble »), y compris quand il a juste" if rng.random() < 0.08 else "assuré",
        # tendance à sauter des questions (logit) : plus forte chez les élèves faibles et lents
        "tendance_impasse": round(rng.gauss(0, 0.5) - 0.6 * theta + (0.9 if lent else 0), 2),
        # habitude de donner un résultat sans démarche : un peu plus fréquente chez les élèves faibles
        "p_resultat_sans_justification": round(min(0.2, max(0.0, 0.05 - 0.03 * theta + rng.gauss(0, 0.03))), 3),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--seed", default="eleves-v2")
    a = ap.parse_args()
    eleves = [make_eleve(i, random.Random(f"{a.seed}|{i}")) for i in range(1, a.n + 1)]
    out = ROOT / "data" / "eleves"
    out.mkdir(parents=True, exist_ok=True)
    (out / "eleves.json").write_text(json.dumps(eleves, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(eleves)} élèves → {out / 'eleves.json'}")
    print("  niveau :", dict(collections.Counter(e["niveau"] for e in eleves)))
    print("  ton hésitant :", sum(e["ton"] != "assuré" for e in eleves), "— particularités :",
          dict(collections.Counter(p.split(" :")[0] for e in eleves for p in e["particularites"])))
    th = [e["theta"] for e in eleves]
    for k, (opts, rho) in STYLES_CORRELES.items():
        rang = [opts.index(e["style"][k]) for e in eleves]
        mx, my = st.mean(th), st.mean(rang)
        r = sum((a - mx) * (b - my) for a, b in zip(th, rang)) / len(th) / (st.pstdev(th) * st.pstdev(rang))
        print(f"  {k:12s} corrélation mesurée avec le niveau : {-r:+.2f} (cible {rho:+.2f}) ; répartition :",
              dict(collections.Counter(e['style'][k].split(' (')[0] for e in eleves)))


if __name__ == "__main__":
    main()
