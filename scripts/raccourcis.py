"""Détecte les « raccourcis » (shortcut learning) dans un jeu de copies générées : indices de SURFACE qui prédisent la note
sans regarder le contenu (ton hésitant, longueur, style…). Un bon jeu de données a des écarts proches de 0.

Usage : python3 scripts/raccourcis.py --gen data/generated_haiku --specs data/specs_pilote.jsonl
"""
import argparse
import json
import re
import statistics as st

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
}


def corr(x, y):
    mx, my, sx, sy = st.mean(x), st.mean(y), st.pstdev(x), st.pstdev(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / len(x) / (sx * sy) if sx and sy else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen", default="data/generated_haiku")
    ap.add_argument("--specs", default="data/specs.jsonl")
    a = ap.parse_args()
    specs = {json.loads(l)["spec_id"]: json.loads(l) for l in open(a.specs)}
    rows = []
    for l in open(f"{a.gen}/copies.jsonl"):
        c = json.loads(l)
        s = specs.get(c["spec_id"])
        if s and s["cas"] not in ("abandon", "hors_sujet"):  # cas extrêmes : la forme EST le signal, exclus
            rows.append((s["note_cible"] / s["note_max"], c["copie"], s))
    notes = [r for r, _, _ in rows]
    print(f"{len(rows)} copies (hors abandon / hors-sujet)")
    print(f"corrélation longueur ↔ note : r = {corr([len(t.split()) for _, t, _ in rows], notes):+.2f}")
    print(f"\n{'indice':48s} fréq   note si présent / absent   écart")
    for nom, pat in INDICES.items():
        has = [bool(re.search(pat, t, re.I)) for _, t, _ in rows]
        p = [r for (r, _, _), h in zip(rows, has) if h]
        q = [r for (r, _, _), h in zip(rows, has) if not h]
        if p and q:
            alerte = "  ⚠" if abs(st.mean(p) - st.mean(q)) > 0.2 and len(p) >= 10 else ""
            print(f"{nom:48s} {len(p):4d}   {st.mean(p):.2f} / {st.mean(q):.2f}           {st.mean(p) - st.mean(q):+.2f}{alerte}")


if __name__ == "__main__":
    main()
