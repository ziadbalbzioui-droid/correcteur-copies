"""Détecte les « raccourcis » (shortcut learning) dans un jeu de copies générées : indices de SURFACE qui prédisent la note
sans regarder le contenu (ton hésitant, longueur, style…). Un bon jeu de données a des écarts proches de 0.

Trois analyses :
  1. indices connus (regex) : note moyenne si présent / absent ;
  2. longueur ↔ note (globale et à profil fixé) ;
  3. NOUVEAUX motifs : mots et débuts/fins de copie sur- ou sous-représentés dans les copies faibles vs fortes
     (sert à repérer un tic qui apparaît — ex. une formule finale que le générateur réserve aux copies fausses).

Usage :
  python3 scripts/raccourcis.py --gen data/generated_haiku --specs data/specs_pilote.jsonl     (copies importées)
  python3 scripts/raccourcis.py --lots "nuit_0[0-8]?"                                          (sorties brutes Haiku)
  options : --json rapport.json (sauvegarde), --exemples 3 (extraits par motif détecté)
"""
import argparse
import glob
import json
import math
import pathlib
import re
import statistics as st
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[1]

INDICES = {
    "je pense que": r"je pense",
    "hésitation (je crois, il me semble, ?)": r"je crois|il me semble|pas s[uû]r|\?",
    "« c'est bon »": r"c'est bon|ça marche",
    "abréviations (dc, cad, pcq)": r"\bdc\b|\bcad\b|\bpcq\b",
    "rature ~~": r"~~",
    "« on sait que »": r"on sait que",
    "unités SI présentes": r"\b(m/s|mol/L|g/mol|J|W|Hz|kg|mol|V|A|Pa|°C|s)\b",
    "expression littérale": r"[A-Za-zΔτλ]\w* ?= ?[A-Za-zΔτλ√(]",
    "formule finale creuse (voilà, ce qu'il fallait…)": r"voilà|c'est (la|ce qu'il fallait)|comme (annoncé|demandé|attendu)|ce qu'il fallait",
    "« donc » en tête de ligne": r"(^|\n)\s*(donc|dc)\b",
    "conclusion explicite (« finalement », « en conclusion »)": r"finalement|en conclusion|au final|on en conclut",
    "point d'exclamation": r"!",
    "majuscule en début de copie": r"^\s*[A-ZÉÈ]",
    "lignes vides / aérée": r"\n\s*\n",
}
SEUIL_ECART, SEUIL_N, SEUIL_R = 0.15, 10, 0.25
MOT = re.compile(r"[a-zàâçéèêëîïôûùüÿœ']{2,}", re.I)


def corr(x, y):
    if len(x) < 3:
        return 0.0
    mx, my, sx, sy = st.mean(x), st.mean(y), st.pstdev(x), st.pstdev(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / len(x) / (sx * sy) if sx and sy else 0.0


def charger(a):
    specs = {}
    for f in (a.specs, "data/specs_pilote.jsonl"):
        p = ROOT / f
        if p.exists():
            for l in open(p, encoding="utf-8"):
                s = json.loads(l)
                specs.setdefault(s["spec_id"], s)
    copies = []
    if a.lots:
        fichiers = sorted({f for m in a.lots.split(",") for f in glob.glob(str(ROOT / "data" / "copies_haiku" / f"{m}.json"))})
        print(f"{len(fichiers)} fichiers de sortie lus")
        for f in fichiers:
            try:
                copies += [it for it in json.load(open(f, encoding="utf-8")) if isinstance(it, dict)]
            except json.JSONDecodeError:
                print(f"  ! {f} : JSON invalide, ignoré")
    else:
        copies = [json.loads(l) for l in open(ROOT / a.gen / "copies.jsonl", encoding="utf-8")]
    styles = {}
    p = ROOT / "data" / "batches_haiku_nuit" / "styles_echanges.json"
    if p.exists():
        styles = json.load(open(p, encoding="utf-8"))
    rows = []
    for c in copies:
        s = specs.get(c.get("spec_id"))
        if s and s["cas"] not in ("abandon", "hors_sujet") and s["note_max"]:  # cas extrêmes : la forme EST le signal
            rows.append(dict(note=s["note_cible"] / s["note_max"], txt=str(c.get("copie", "")), s=s,
                             style=styles.get(s["spec_id"], s["profil"]), ajust=bool(c.get("ajustement"))))
    return rows


def extrait(txt, pat, n=70):
    m = re.search(pat, txt, re.I)
    if not m:
        return txt[:n].replace("\n", " / ")
    d = max(0, m.start() - n // 2)
    return "…" + txt[d: d + n].replace("\n", " / ") + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", default="data/generated_haiku")
    ap.add_argument("--specs", default="data/specs.jsonl")
    ap.add_argument("--lots", help="motif glob des sorties brutes dans data/copies_haiku (ex. 'nuit_0[0-8]?' ; plusieurs séparés par des virgules)")
    ap.add_argument("--json", help="écrit le rapport (alertes) dans ce fichier")
    ap.add_argument("--exemples", type=int, default=2)
    a = ap.parse_args()
    rows = charger(a)
    if not rows:
        return print("Aucune copie trouvée.")
    notes = [r["note"] for r in rows]
    alertes = []
    print(f"{len(rows)} copies (hors abandon / hors-sujet) — note moyenne {st.mean(notes):.2f}")

    # 1. indices connus
    print(f"\n1. INDICES CONNUS\n{'indice':56s} fréq   présent / absent   écart")
    for nom, pat in INDICES.items():
        has = [bool(re.search(pat, r["txt"], re.I)) for r in rows]
        p = [r["note"] for r, h in zip(rows, has) if h]
        q = [r["note"] for r, h in zip(rows, has) if not h]
        if len(p) >= 3 and q:
            e = st.mean(p) - st.mean(q)
            flag = abs(e) > SEUIL_ECART and len(p) >= SEUIL_N
            print(f"{nom:56s} {len(p):5d}   {st.mean(p):.2f} / {st.mean(q):.2f}      {e:+.2f}{'  ⚠' if flag else ''}")
            if flag:
                ex = [extrait(r["txt"], pat) for r, h in zip(rows, has) if h][: a.exemples]
                alertes.append(dict(type="indice", nom=nom, freq=len(p), ecart=round(e, 2), exemples=ex))

    # 2. longueur
    lg = [len(r["txt"].split()) for r in rows]
    r_glob = corr(lg, notes)
    print(f"\n2. LONGUEUR ↔ NOTE : r = {r_glob:+.2f}{'  ⚠' if abs(r_glob) > SEUIL_R else ''}  (à style fixé :", end=" ")
    par_style = defaultdict(list)
    for r, l in zip(rows, lg):
        par_style[r["style"]].append((l, r["note"]))
    rs = {k: corr([x for x, _ in v], [y for _, y in v]) for k, v in par_style.items() if len(v) >= 30}
    print(", ".join(f"{k} {v:+.2f}" for k, v in rs.items()) + ")")
    if abs(r_glob) > SEUIL_R:
        alertes.append(dict(type="longueur", r=round(r_glob, 2), par_style={k: round(v, 2) for k, v in rs.items()}))
    print("   note moyenne par style d'écriture : " +
          ", ".join(f"{k} {st.mean([y for _, y in v]):.2f} (n={len(v)})" for k, v in sorted(par_style.items())))
    aj = [r["note"] for r in rows if r["ajust"]]
    if aj:
        print(f"   copies avec ajustement : {len(aj)} (note moyenne {st.mean(aj):.2f})")

    # 3. nouveaux motifs : mots / premier et dernier mot, faibles (<0.4) vs fortes (>0.7)
    faibles = [r for r in rows if r["note"] < 0.4]
    fortes = [r for r in rows if r["note"] > 0.7]
    print(f"\n3. NOUVEAUX MOTIFS (faibles n={len(faibles)} vs fortes n={len(fortes)}) — mots présents dans ≥2 % des copies")
    if faibles and fortes:
        def feats(r):
            mots = MOT.findall(r["txt"].lower())
            f = set(mots)
            if mots:
                f |= {f"<début> {mots[0]}", f"<fin> {mots[-1]}"}
            return f
        cf, cF = Counter(), Counter()
        for r in faibles:
            cf.update(feats(r))
        for r in fortes:
            cF.update(feats(r))
        cands = []
        for w in set(cf) | set(cF):
            pf, pF = cf[w] / len(faibles), cF[w] / len(fortes)
            if max(pf, pF) < 0.02 or cf[w] + cF[w] < 15:
                continue
            lr = math.log((pf + 0.005) / (pF + 0.005))  # >0 : marqueur de copie faible
            if abs(lr) > math.log(2.5):
                cands.append((abs(lr), w, pf, pF, lr))
        cands.sort(reverse=True)
        print(f"{'motif':28s} %faibles %fortes  ratio   (ratio>1 : signale une copie FAUSSE)")
        for _, w, pf, pF, lr in cands[:25]:
            print(f"{w:28s} {pf:7.1%} {pF:7.1%}  ×{math.exp(lr):5.1f}")
        for _, w, pf, pF, lr in cands[:15]:
            mot = w.split()[-1]
            ex = [extrait(r["txt"], re.escape(mot)) for r in (faibles if lr > 0 else fortes) if mot in r["txt"].lower()]
            alertes.append(dict(type="motif", motif=w, pct_faibles=round(pf, 3), pct_fortes=round(pF, 3),
                                ratio=round(math.exp(lr), 1), exemples=ex[: a.exemples]))
        print("   ⚠ Beaucoup de ces motifs sont du CONTENU légitime (une erreur de physique précise, un mot de la "
              "bonne méthode) : seuls les tics de FORME (ton, ponctuation, formules toutes faites, mise en page) "
              "sont des raccourcis à corriger.")

    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(dict(n=len(rows), r_longueur=round(r_glob, 2), alertes=alertes),
                                                   ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\nRapport : {a.json} ({len(alertes)} alertes)")


if __name__ == "__main__":
    main()
