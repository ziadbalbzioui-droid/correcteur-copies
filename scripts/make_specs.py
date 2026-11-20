"""Génère les fiches (specs) des copies à rédiger : data/specs.jsonl.

Chaque fiche fixe AVANT la rédaction : le profil d'élève, le cas (standard, parfait, hors sujet…),
les critères validés ou ratés, l'erreur à commettre pour chaque critère raté, et donc la note.
Le LLM rédacteur ne décide jamais de la note : il ne fait qu'écrire la copie correspondante.

Équilibrage (cas standard) : la note cible est tirée uniformément parmi les notes atteignables
de la question, puis le profil est choisi selon P(profil | note) ∝ poids × P(note | profil),
puis la combinaison de critères selon sa probabilité sous ce profil.

Usage :
  python scripts/make_specs.py                       # toutes les questions, 50 copies chacune
  python scripts/make_specs.py --n 5 --exercices datation,la-yaourtiere --out data/specs_pilote.jsonl
"""
import argparse
import collections
import itertools
import math
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
RESULTAT = {"calcul", "lecture", "conclusion", "unite"}
DEMARCHE = {"raisonnement", "expression", "equation"}


def weighted_choice(rng, items):
    """items : liste de (valeur, poids)."""
    tot = sum(w for _, w in items)
    r = rng.random() * tot
    acc = 0.0
    for v, w in items:
        acc += w
        if r <= acc:
            return v
    return items[-1][0]


def subsets_by_score(q):
    """Toutes les combinaisons valide/raté des critères, groupées par note (arrondie)."""
    crit = q["criteres"]
    groups = collections.defaultdict(list)
    for combo in itertools.product([False, True], repeat=len(crit)):
        score = round(sum(c["points"] for c, ok in zip(crit, combo) if ok), 2)
        groups[score].append(combo)
    return groups


def combo_likelihood(q, combo, prof):
    p = 1.0
    for c, ok in zip(q["criteres"], combo):
        pr = prof["p_reussite"][c["nature"]]
        p *= pr if ok else (1 - pr)
    return p


def pick_target_score(rng, cfg, q, groups):
    """Note cible : uniforme par tranche de note relative, extrêmes (0 et max) sous-pondérés."""
    eq = cfg["equilibrage_notes"]
    nb = eq["n_tranches"]
    scores = sorted(groups)
    tranche = {s: min(nb - 1, math.floor(nb * s / q["points"])) for s in scores}
    par_tranche = collections.Counter(tranche.values())
    items = []
    for s in scores:
        w = 1.0 / par_tranche[tranche[s]]
        if s == 0 or s == round(q["points"], 2):
            w *= eq["poids_extremes"]
        items.append((s, w))
    return weighted_choice(rng, items)


def choose_case(rng, cfg, q):
    cas = weighted_choice(rng, [(k, v) for k, v in cfg["cas"].items() if not k.startswith("_")])
    natures = {c["nature"] for c in q["criteres"]}
    if cas == "methode_alternative" and not q["alternatives"]:
        cas = "standard"
    if cas == "resultat_sans_justification" and not (natures & RESULTAT and natures & DEMARCHE):
        cas = "standard"
    return cas


def pick_error(rng, cfg, q, crit, generiques):
    specifiques = [e["desc"] for e in q["erreurs"] if e["critere"] == crit["id"]]
    if specifiques and rng.random() < cfg["p_erreur_specifique"]:
        return rng.choice(specifiques)
    return rng.choice(generiques["par_nature"][crit["nature"]])


def make_spec(rng, cfg, profils, generiques, ex, q, k, groups):
    cas = choose_case(rng, cfg, q)
    profs = profils["profils"]
    if cas == "standard":
        target = pick_target_score(rng, cfg, q, groups) if cfg["equilibrage_notes"]["actif"] else None
        if target is None:
            prof_name = weighted_choice(rng, [(n, p["poids"]) for n, p in profs.items()])
            combo = tuple(rng.random() < profs[prof_name]["p_reussite"][c["nature"]] for c in q["criteres"])
        else:
            post = []
            for n, p in profs.items():
                lik = sum(combo_likelihood(q, cb, p) for cb in groups[target])
                post.append((n, p["poids"] * lik))
            prof_name = weighted_choice(rng, post)
            combo = weighted_choice(rng, [(cb, combo_likelihood(q, cb, profs[prof_name])) for cb in groups[target]])
    else:
        pool = {
            "parfait": ["bon", "excellent"],
            "methode_alternative": ["moyen", "bon", "excellent"],
            "juste_mal_redige": ["en_difficulte", "moyen"],
            "resultat_sans_justification": list(profs),
            "hors_sujet": ["en_difficulte", "moyen"],
            "abandon": ["en_difficulte", "moyen"],
        }[cas]
        prof_name = weighted_choice(rng, [(n, profs[n]["poids"]) for n in pool])
        if cas in ("parfait", "methode_alternative", "juste_mal_redige"):
            combo = tuple(True for _ in q["criteres"])
        elif cas in ("hors_sujet", "abandon"):
            combo = tuple(False for _ in q["criteres"])
        else:
            combo = tuple(c["nature"] in RESULTAT for c in q["criteres"])

    criteres = []
    for c, ok in zip(q["criteres"], combo):
        err = None
        if not ok:
            if cas == "standard":
                err = pick_error(rng, cfg, q, c, generiques)
            elif cas == "resultat_sans_justification":
                err = "Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale."
        criteres.append({"id": c["id"], "points": c["points"], "nature": c["nature"], "attendu": c["attendu"],
                         "valide": ok, "erreur": err})

    transverses = generiques["transverses"]["liste"]
    if cas == "juste_mal_redige":
        defauts = rng.sample(transverses, 3)
    elif prof_name in ("en_difficulte", "moyen") and rng.random() < cfg["p_defauts_forme"]:
        defauts = rng.sample(transverses, rng.randint(1, 2))
    elif rng.random() < cfg["p_defauts_forme"] / 4:
        defauts = rng.sample(transverses, 1)
    else:
        defauts = []

    gen = weighted_choice(rng, [(k_, v) for k_, v in cfg["generateurs"].items() if not k_.startswith("_")])
    note = round(sum(c["points"] for c in criteres if c["valide"]), 2)
    return {
        "spec_id": f"{ex['id']}__{q['id']}__{k:03d}",
        "exercice_id": ex["id"], "question_id": q["id"], "discipline": ex["discipline"],
        "profil": prof_name, "cas": cas, "criteres": criteres, "defauts_forme": defauts,
        "methode_alternative": rng.choice(q["alternatives"]) if cas == "methode_alternative" else None,
        "note_cible": note, "note_max": q["points"], "generateur": gen,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=None, help="copies par question (défaut : config)")
    ap.add_argument("--exercices", default=None, help="liste d'ids séparés par des virgules")
    ap.add_argument("--out", default=str(ROOT / "data" / "specs.jsonl"))
    args = ap.parse_args()

    cfg = P.load_json(ROOT / "config" / "generation.json")
    profils = P.load_json(ROOT / "config" / "profils.json")
    generiques = P.load_json(ROOT / "config" / "erreurs_generiques.json")
    exercises = P.load_exercises(ROOT)
    n = args.n or cfg["copies_par_question"]
    keep = set(args.exercices.split(",")) if args.exercices else None

    specs = []
    for ex_id, ex in exercises.items():
        if keep and ex_id not in keep:
            continue
        for q in ex["questions"]:
            if not q["textuel"]:
                continue
            groups = subsets_by_score(q)
            for k in range(n):
                rng = random.Random(f"{cfg['seed']}|{ex_id}|{q['id']}|{k}")
                specs.append(make_spec(rng, cfg, profils, generiques, ex, q, k, groups))

    P.write_jsonl(args.out, specs)

    # ---- statistiques ----
    print(f"{len(specs)} fiches écrites dans {args.out}")
    for key in ("cas", "profil", "generateur", "discipline"):
        cnt = collections.Counter(s[key] for s in specs)
        print(f"\n{key} :", ", ".join(f"{k} {v} ({v / len(specs):.0%})" for k, v in cnt.most_common()))
    bins = collections.Counter(min(4, math.floor(5 * s["note_cible"] / s["note_max"])) if s["note_max"] else 0 for s in specs)
    print("\nRépartition de la note relative :")
    for b in range(5):
        lab = f"[{b * 20:3d} %–{(b + 1) * 20:3d} %{']' if b == 4 else '['}"
        print(f"  {lab} {'█' * round(60 * bins[b] / len(specs))} {bins[b]}")


if __name__ == "__main__":
    main()
