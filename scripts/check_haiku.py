"""Vérifie les lots rédigés par les sous-agents Haiku (data/copies_haiku/lot_*.json) avant import.

Contrôles : JSON valide, fiches toutes présentes, justification pour chaque critère, pas de LaTeX/Markdown,
pas de fuite de consigne, longueur, ajustements déclarés (fiches incohérentes).
Usage : python scripts/check_haiku.py
"""
import json
import pathlib
import re
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402
from qc import FUITE  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
LATEX = re.compile(r"\$|\\frac|\\text|\\times|\*\*(?!\d)|^#+ ", re.M)  # v**2 (code Python) toléré


def attendus(md):
    return re.findall(r"### Fiche `([^`]+)`", md)


def main():
    specs = {s["spec_id"]: s for s in P.read_jsonl(ROOT / "data" / "specs.jsonl")}
    specs.update({s["spec_id"]: s for s in P.read_jsonl(ROOT / "data" / "specs_pilote.jsonl")})  # pilote prioritaire (__000/__001)
    profils = P.load_json(ROOT / "config" / "profils.json")["profils"]
    pb, total, ok_items = Counter(), 0, []
    mds = sorted((ROOT / "data" / "batches_haiku").glob("lot_*.md")) + sorted((ROOT / "data" / "batches_haiku_nuit").glob("nuit_*.md"))
    for md in mds:
        num = md.stem.split("_")[1]
        out = ROOT / "data" / "copies_haiku" / f"{md.stem}.json"
        ids = attendus(md.read_text(encoding="utf-8"))
        total += len(ids)
        if not out.exists():
            pb["lot absent"] += len(ids)
            continue
        try:
            items = json.loads(out.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            print(f"  ! lot {num} : JSON invalide ({e})")
            pb["lot JSON invalide"] += len(ids)
            continue
        got = {it.get("spec_id"): it for it in items if isinstance(it, dict)}
        for sid in ids:
            it = got.get(sid)
            if not it:
                pb["fiche manquante"] += 1
                continue
            s = specs[sid]
            copie = str(it.get("copie", ""))
            raisons = []
            if any(c["id"] not in (it.get("justifications") or {}) for c in s["criteres"]):
                raisons.append("justification manquante")
            if LATEX.search(copie):
                raisons.append("LaTeX/Markdown")
            if FUITE.search(copie):
                raisons.append("fuite consigne")
            if not copie.strip() and s["cas"] != "abandon":
                raisons.append("copie vide")
            if len(copie.split()) > 3 * profils[s["profil"]]["mots"][1] * 2:
                raisons.append("trop longue")
            if it.get("ajustement"):
                pb["(info) ajustement déclaré"] += 1
            for r in raisons:
                pb[r] += 1
            if not raisons:
                ok_items.append(it)
    print(f"Fiches attendues : {total} — copies valides : {len(ok_items)} ({len(ok_items) / max(total, 1):.0%})")
    for k, v in pb.most_common():
        print(f"  - {k} : {v}")
    mots = [len(it["copie"].split()) for it in ok_items]
    if mots:
        print(f"Longueur moyenne : {sum(mots) / len(mots):.0f} mots")
    ouvertures = Counter(" ".join(it["copie"].split()[:3]).lower() for it in ok_items)
    print("Ouvertures les plus fréquentes :", ouvertures.most_common(5))


if __name__ == "__main__":
    main()
