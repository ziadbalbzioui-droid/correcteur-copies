"""Contrôle qualité des données générées.

Entrées (dossier --gen, par défaut data/generated/) : copies.jsonl, justifs.jsonl, aveugle.jsonl
Sorties : qc.jsonl (verdict par fiche), revue_humaine.md (échantillon à relire), rapport à l'écran.

Contrôles :
  - copie vide / trop longue / fuite de consignes (« erreur volontaire », « critère »…) ;
  - justification JSON invalide ;
  - désaccord entre la note imposée et la recorrection à l'aveugle (autre modèle) :
    écart relatif > qc.ecart_note_max_relatif → rejet (le texte ne correspond probablement pas à la fiche).

Le taux d'accord avec le correcteur aveugle sert d'estimation (pessimiste) du bruit sur les labels :
il mélange les erreurs de rédaction et celles du correcteur aveugle. La relecture humaine de
revue_humaine.md permet de séparer les deux.
"""
import argparse
import collections
import pathlib
import random
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
# Fuites de consignes du rédacteur. Attention : « critère » ou « C1 » peuvent être légitimes dans une copie
# (critères médicaux, constante d'intégration C1…), on ne cible donc que des formulations sans ambiguïté.
FUITE = re.compile(r"(erreur (volontaire|imposée|à commettre)|crit[eè]re C\d|\[VALID|\[RAT|(VALIDÉ|RATÉ)\b|la fiche|"
                   r"en tant qu.(IA|assistant|mod[eè]le)|voici (la|une|ma) (copie|réponse)|copie de l'[ée]l[èe]ve|"
                   r"je vais (r[ée]diger|[ée]crire)|^(réponse|copie)\s*:)", re.I | re.M)


def qwk(a, b, k=5):
    """Kappa pondéré quadratique entre deux listes d'entiers dans [0, k-1]."""
    n = len(a)
    if n == 0:
        return float("nan")
    O = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        O[x][y] += 1
    ha = [sum(r) for r in O]
    hb = [sum(O[i][j] for i in range(k)) for j in range(k)]
    num = den = 0.0
    for i in range(k):
        for j in range(k):
            w = (i - j) ** 2 / (k - 1) ** 2
            num += w * O[i][j]
            den += w * ha[i] * hb[j] / n
    return 1 - num / den if den else 1.0


def bucket(note, maxi, k=5):
    return min(k - 1, int(round((k - 1) * note / maxi))) if maxi else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", default=str(ROOT / "data" / "generated"))
    ap.add_argument("--specs", default=str(ROOT / "data" / "specs.jsonl"))
    args = ap.parse_args()
    gdir = pathlib.Path(args.gen)

    cfg = P.load_json(ROOT / "config" / "generation.json")
    profils = P.load_json(ROOT / "config" / "profils.json")
    exercises = P.load_exercises(ROOT)
    specs = {s["spec_id"]: s for s in P.read_jsonl(args.specs)}
    specs.update({s["spec_id"]: s for s in P.read_jsonl(gdir / "specs.jsonl")})  # fiches propres au dossier (import manuel)
    copies = {r["spec_id"]: r for r in P.read_jsonl(gdir / "copies.jsonl")}
    justifs = {r["spec_id"]: r for r in P.read_jsonl(gdir / "justifs.jsonl")}
    aveugle = {r["spec_id"]: r for r in P.read_jsonl(gdir / "aveugle.jsonl")}
    if not copies:
        sys.exit(f"Aucune copie trouvée dans {gdir}")

    seuil = cfg["qc"]["ecart_note_max_relatif"]
    verdicts, raisons_cnt = [], collections.Counter()
    cible_b, aveugle_b, crit_acc = [], [], []
    mae_rel = []
    for sid, c in copies.items():
        s = specs.get(sid)
        if not s:
            continue
        ex, q = P.get_question(exercises, s["exercice_id"], s["question_id"])
        raisons = []
        mots = len(c["copie"].split())
        mx = profils["profils"][s["profil"]]["mots"][1] * (2 if "Résolution de problème" in q["enonce"] else 1)
        if mots < 2 and s["cas"] != "abandon":
            raisons.append("copie_vide")
        if mots > 3 * mx:
            raisons.append("trop_longue")
        if FUITE.search(c["copie"]):
            raisons.append("fuite_consigne")
        cible = None
        if sid in justifs:
            cible = P.target_from_justification(s, P.extract_json(justifs[sid]["sortie_brute"]))
            if cible is None:
                raisons.append("justification_invalide")
        else:
            raisons.append("justification_absente")
        note_av = None
        if sid in aveugle:
            av = P.note_from_grader(P.extract_json(aveugle[sid]["sortie_brute"]), q)
            if av is None:
                raisons_cnt["aveugle_illisible (non bloquant)"] += 1
            else:
                note_av = av["note"]
                ecart = abs(note_av - s["note_cible"]) / s["note_max"]
                mae_rel.append(ecart)
                cible_b.append(bucket(s["note_cible"], s["note_max"]))
                aveugle_b.append(bucket(note_av, s["note_max"]))
                for cr in s["criteres"]:
                    crit_acc.append((av["points"][cr["id"]] > 0) == cr["valide"])
                if ecart > seuil:
                    raisons.append("desaccord_aveugle")
        for r in raisons:
            raisons_cnt[r] += 1
        verdicts.append({"spec_id": sid, "ok": not raisons, "raisons": raisons, "note_cible": s["note_cible"],
                         "note_aveugle": note_av, "note_max": s["note_max"], "cas": s["cas"], "generateur": s["generateur"]})

    P.write_jsonl(gdir / "qc.jsonl", verdicts)
    n, ok = len(verdicts), sum(v["ok"] for v in verdicts)
    print(f"Copies contrôlées : {n} — conservées : {ok} ({ok / n:.1%}) — rejetées : {n - ok}")
    for r, k in raisons_cnt.most_common():
        print(f"  - {r} : {k} ({k / n:.1%})")
    if mae_rel:
        print("\nAccord note imposée ↔ correcteur aveugle (avant filtrage) :")
        print(f"  accord par critère      : {sum(crit_acc) / len(crit_acc):.1%}")
        print(f"  écart moyen (note/max)  : {sum(mae_rel) / len(mae_rel):.1%}")
        print(f"  QWK (5 niveaux)         : {qwk(cible_b, aveugle_b):.3f}")
        par_cas = collections.defaultdict(list)
        for v in verdicts:
            if v["note_aveugle"] is not None:
                par_cas[v["cas"]].append(abs(v["note_aveugle"] - v["note_cible"]) / v["note_max"])
        print("  écart moyen par cas     : " + ", ".join(f"{k} {sum(x) / len(x):.0%}" for k, x in sorted(par_cas.items())))
        par_gen = collections.defaultdict(list)
        for v in verdicts:
            par_gen[v["generateur"]].append(v["ok"])
        print("  taux conservé par générateur : " + ", ".join(f"{k} {sum(x) / len(x):.0%}" for k, x in par_gen.items()))

    # ---- échantillon pour relecture humaine ----
    rng = random.Random(0)
    kept = [v for v in verdicts if v["ok"]]
    ech = rng.sample(kept, max(1, int(len(kept) * cfg["qc"]["taux_echantillon_revue"]))) if kept else []
    lines = ["# Relecture humaine — échantillon aléatoire de copies conservées", "",
             "Pour chaque copie, vérifier : (1) la copie respecte-t-elle la fiche ? (2) la note imposée est-elle celle que tu aurais mise ?",
             "Noter OK / KO dans la case. Taux de KO = estimation du bruit sur les labels.", ""]
    for v in ech:
        s, c = specs[v["spec_id"]], copies[v["spec_id"]]
        ex, q = P.get_question(exercises, s["exercice_id"], s["question_id"])
        lines += [f"## {v['spec_id']} — {s['profil']} / {s['cas']} — note imposée {P.fmt_pts(s['note_cible'])}/{P.fmt_pts(s['note_max'])}"
                  f" (aveugle : {P.fmt_pts(v['note_aveugle']) if v['note_aveugle'] is not None else '—'})",
                  f"**Question** : {q['enonce']}", "", "**Copie** :", "", "> " + c["copie"].replace("\n", "\n> "), "",
                  "**Fiche** :", P.decision_text(s), "", "- [ ] OK   - [ ] KO — remarque :", ""]
    (gdir / "revue_humaine.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"\nÉchantillon de relecture : {len(ech)} copies → {gdir / 'revue_humaine.md'}")


if __name__ == "__main__":
    main()
