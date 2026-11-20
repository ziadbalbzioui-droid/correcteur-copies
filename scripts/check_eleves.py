"""Contrôle des copies complètes par élève (data/copies_eleves/eleves_XXXX.json) et liste des lots restants.

  python3 scripts/check_eleves.py --restants [--max 20]   → lots sans sortie (dans l'ordre de priorité)
  python3 scripts/check_eleves.py                        → contrôle des sorties (JSON valide, élèves et questions
                                                            présents, justifications, LaTeX, invalides à supprimer)
  python3 scripts/check_eleves.py --supprimer-invalides  → supprime les sorties JSON illisibles (à refaire)
"""
import argparse
import gzip
import json
import pathlib
import re
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from check_haiku import LATEX  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOTS = ROOT / "data" / "batches_haiku_eleves"
SORTIES = ROOT / "data" / "copies_eleves"


def attendus(md):
    ex = re.search(r'"exercice_id": "([^"]+)"', md).group(1)
    return ex, re.findall(r"^## Élève (E\d+)", md, re.M)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--restants", action="store_true")
    ap.add_argument("--max", type=int, default=0)
    ap.add_argument("--supprimer-invalides", action="store_true")
    a = ap.parse_args()
    mds = sorted(LOTS.glob("eleves_*.md"))
    if not mds:
        sys.exit("Aucun lot : lance d'abord python3 scripts/make_batches_eleves.py")
    if a.restants:
        r = [m.stem for m in mds if not (SORTIES / f"{m.stem}.json").exists()]
        print(f"{len(r)} lots restants sur {len(mds)}")
        print(" ".join(r[: a.max] if a.max else r))
        return
    fiches = {}
    with gzip.open(ROOT / "data" / "eleves" / "fiches_eleves.jsonl.gz", "rt", encoding="utf-8") as f:
        for l in f:
            fi = json.loads(l)
            fiches[fi["fiche_id"]] = fi
    pb, ok, total, reports, ajust = Counter(), 0, 0, 0, 0
    for md in mds:
        ex, ids = attendus(md.read_text(encoding="utf-8"))
        out = SORTIES / f"{md.stem}.json"
        if not out.exists():
            continue
        total += len(ids)
        try:
            items = json.loads(out.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pb["lot JSON invalide"] += len(ids)
            print(f"  ! {out.name} : JSON invalide" + (" → supprimé" if a.supprimer_invalides else ""))
            if a.supprimer_invalides:
                out.unlink()
            continue
        got = {it.get("eleve_id"): it for it in items if isinstance(it, dict)}
        for eid in ids:
            it = got.get(eid)
            if not it:
                pb["élève manquant"] += 1
                continue
            fi = fiches[f"{eid}__{ex}"]
            rep, just = it.get("reponses") or {}, it.get("justifications") or {}
            raisons = set()
            for fq in fi["questions"]:
                qid = fq["question_id"]
                if qid not in rep:
                    raisons.add("question manquante")
                    continue
                if fq["cas"] == "non_traitee":
                    if str(rep[qid]).strip():
                        raisons.add("question non traitée remplie")
                    continue
                if not str(rep[qid]).strip():
                    raisons.add("réponse vide")
                if any(c["id"] not in (just.get(qid) or {}) for c in fq["criteres"]):
                    raisons.add("justification manquante")
                if LATEX.search(str(rep[qid])):
                    raisons.add("LaTeX/Markdown")
            reports += len(it.get("reports_erreur") or [])
            ajust += bool(it.get("ajustement"))
            for r in raisons:
                pb[r] += 1
            ok += not raisons
    print(f"Lots rédigés : {sum((SORTIES / f'{m.stem}.json').exists() for m in mds)} / {len(mds)}")
    print(f"Copies attendues dans ces lots : {total} — copies valides : {ok} ({ok / max(total, 1):.0%})")
    print(f"Reports d'erreur déclarés : {reports} — ajustements : {ajust}")
    for k, v in pb.most_common():
        print(f"  - {k} : {v}")


if __name__ == "__main__":
    main()
