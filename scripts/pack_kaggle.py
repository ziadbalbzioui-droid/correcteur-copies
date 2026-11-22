"""Prépare l'archive à téléverser comme « Dataset » Kaggle : dist/correcteur-data.zip

Contenu : data/exercices/, data/specs*.jsonl, data/eleves/ (élèves + fiches), data/copies_eleves/ (copies Haiku, référence),
config/, prompts/, scripts/ (pas les PDF bruts).
Usage : python scripts/pack_kaggle.py
"""
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    out = dist / "correcteur-data.zip"
    files = []
    for pattern in ("data/exercices/*.json", "data/copies_claude/*.json", "data/generated_haiku/copies.jsonl", "data/specs*.jsonl", "data/eleves/*.json", "data/eleves/*.gz", "data/copies_eleves/eleves_*.json", "data/final/test_eval.jsonl", "data/final/train.jsonl", "data/final/val.jsonl", "config/*.json", "prompts/*.txt", "scripts/*.py"):
        files += sorted(ROOT.glob(pattern))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.relative_to(ROOT))
    print(f"{len(files)} fichiers → {out} ({out.stat().st_size / 1e6:.1f} Mo)")


if __name__ == "__main__":
    main()
