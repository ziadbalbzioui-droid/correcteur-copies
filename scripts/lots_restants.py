"""Liste les lots de nuit (data/batches_haiku_nuit/nuit_XXX.md) dont la sortie data/copies_haiku/nuit_XXX.json manque.

Usage : python3 scripts/lots_restants.py [--prefixe nuit]
"""
import argparse
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefixe", default="nuit")
    args = ap.parse_args()
    lots = sorted((ROOT / "data" / f"batches_haiku_{args.prefixe}").glob(f"{args.prefixe}_*.md"))
    restants = [f.stem for f in lots if not (ROOT / "data" / "copies_haiku" / f"{f.stem}.json").exists()]
    print(f"{len(restants)} lots restants sur {len(lots)}")
    print(" ".join(restants))


if __name__ == "__main__":
    main()
