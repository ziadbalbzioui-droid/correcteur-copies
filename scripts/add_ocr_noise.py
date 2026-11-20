"""Démonstration / calibration du bruit OCR simulé.

Usage :
  python scripts/add_ocr_noise.py "v = d/Δt = 0,50/50,9 = 9,82×10^-3 m/s" --cer 0.04
  python scripts/add_ocr_noise.py --calibrer 0.04      # vérifie que le CER obtenu ≈ CER demandé

Une fois l'OCR réel évalué (CER mesuré sur tes copies), reporte ce CER dans config/generation.json
(bruit_ocr.cer) pour que le correcteur s'entraîne sur un bruit réaliste.
"""
import argparse
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402

EXEMPLE = ("On sait que tR = ln(1,0650)/λ avec λ = ln2/t1/2 donc tR = ln(1,0650)×4,88×10^10/ln2 "
           "= 4,43×10^9 ans. La roche a plus de 4 milliards d'années, c'est cohérent avec l'âge de la Terre.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("texte", nargs="?", default=EXEMPLE)
    ap.add_argument("--cer", type=float, default=0.04)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--calibrer", type=float, default=None)
    args = ap.parse_args()
    if args.calibrer is not None:
        tot = 0.0
        for k in range(200):
            noisy = P.add_ocr_noise(EXEMPLE, args.calibrer, random.Random(k))
            tot += P.char_error_rate(EXEMPLE, noisy)
        print(f"CER demandé {args.calibrer:.3f} → CER mesuré moyen {tot / 200:.3f}")
        return
    noisy = P.add_ocr_noise(args.texte, args.cer, random.Random(args.seed))
    print("Original :", args.texte)
    print("Bruité   :", noisy)
    print(f"CER réel : {P.char_error_rate(args.texte, noisy):.3f}")


if __name__ == "__main__":
    main()
