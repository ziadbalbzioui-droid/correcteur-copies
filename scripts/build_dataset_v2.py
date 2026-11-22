"""Assemble le dataset d'affinage du correcteur (format conversationnel, compatible Unsloth / TRL SFTTrainer).

Sources (toutes à note connue par construction) :
  - copies par question Haiku : data/copies_haiku/{lot,nuit}_*.json  (fiches data/specs*.jsonl)
  - copies complètes par élève Haiku : data/copies_eleves/eleves_*.json (fiches data/eleves/fiches_eleves.jsonl.gz),
    découpées en un exemple par question AVEC les réponses précédentes de l'élève en contexte (report d'erreur)
  - pilote Qwen/Ministral v2 gardé au contrôle aveugle : data/generated_pilote_v2 (autre style d'écriture)
Une ligne = {"messages": [system, user, assistant], "meta": {...}} ; assistant = JSON {"criteres": [...], "note": x}.

Séparation PAR EXERCICE (config/generation.json → split) : val et test = sujets jamais vus à l'entraînement.
Le jeu de test est aussi écrit en version « propre » et « bruitée OCR » pour mesurer la robustesse.

Usage : python3 scripts/build_dataset_v2.py
"""
import collections
import glob
import gzip
import json
import pathlib
import random
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as P  # noqa: E402
from qc import FUITE  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
LATEX = re.compile(r"\$|\\frac|\\text|\\times|\*\*(?!\d)|^#+ ", re.M)
SYSTEME = (ROOT / "prompts" / "correcteur_system_ft.txt").read_text(encoding="utf-8").strip()


def cible(criteres, justifs):
    crit = [{"id": c["id"], "points": c["points"] if c["valide"] else 0,
             "justification": str((justifs or {}).get(c["id"], "")).strip()} for c in criteres]
    return json.dumps({"criteres": crit, "note": round(sum(x["points"] for x in crit), 2)}, ensure_ascii=False)


def user_msg(exercises, prompts, ex_id, q_id, copie, contexte=None):
    ex, q = P.get_question(exercises, ex_id, q_id)
    txt = P.grader_user_text(ex, q, copie, prompts)
    if contexte:
        txt += ("\n\nRéponses du même élève aux questions précédentes (pour appliquer le report d'erreur, ne pas les noter) :\n"
                + contexte)
    return txt


def propre(copie):
    return bool(copie.strip()) and not LATEX.search(copie) and not FUITE.search(copie)


def main():
    cfg = P.load_json(ROOT / "config" / "generation.json")
    exercises, prompts = P.load_exercises(ROOT), P.load_prompts(ROOT)
    val_ex, test_ex = set(cfg["split"]["val"]), set(cfg["split"]["test_synth"])
    cer, p_bruit = cfg["bruit_ocr"]["cer"], cfg["bruit_ocr"]["p_version_bruitee"]
    split_de = lambda ex_id: "val" if ex_id in val_ex else "test" if ex_id in test_ex else "train"
    lignes, rejets = collections.defaultdict(list), collections.Counter()

    def ajouter(source, uid, ex_id, q_id, copie, criteres, justifs, contexte=None, meta=None):
        sp = split_de(ex_id)
        if ex_id not in exercises:
            rejets["exercice inconnu"] += 1
            return
        versions = [("propre", copie), ("ocr", P.add_ocr_noise(copie, cer, random.Random("ocr|" + uid)))] if sp == "test" \
            else [("ocr" if random.Random("bruit|" + uid).random() < p_bruit else "propre", None)]
        for nom, txt in versions:
            if txt is None:
                txt = P.add_ocr_noise(copie, cer, random.Random("ocr|" + uid)) if nom == "ocr" else copie
            notes = [c["points"] if c["valide"] else 0 for c in criteres]
            lignes[sp if sp != "test" else f"test_{nom}"].append({
                "messages": [{"role": "system", "content": SYSTEME},
                             {"role": "user", "content": user_msg(exercises, prompts, ex_id, q_id, txt, contexte)},
                             {"role": "assistant", "content": cible(criteres, justifs)}],
                "meta": dict(meta or {}, id=uid, source=source, exercice_id=ex_id, question_id=q_id, version=nom,
                             note=round(sum(notes), 2), note_max=round(sum(c["points"] for c in criteres), 2))})

    # 1) copies par question Haiku
    specs = {s["spec_id"]: s for s in P.read_jsonl(ROOT / "data" / "specs.jsonl")}
    specs.update({s["spec_id"]: s for s in P.read_jsonl(ROOT / "data" / "specs_pilote.jsonl")})
    for f in sorted(glob.glob(str(ROOT / "data" / "copies_haiku" / "*_*.json"))):
        try:
            items = json.load(open(f, encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        for it in items:
            s = specs.get(it.get("spec_id"))
            copie = str(it.get("copie", ""))
            if not s:
                rejets["fiche inconnue"] += 1
                continue
            if s["cas"] != "abandon" and not propre(copie):
                rejets["copie invalide (vide, LaTeX, fuite)"] += 1
                continue
            if any(c["id"] not in (it.get("justifications") or {}) for c in s["criteres"]):
                rejets["justification manquante"] += 1
                continue
            ajouter("haiku_question", s["spec_id"], s["exercice_id"], s["question_id"], copie, s["criteres"],
                    it["justifications"], meta={"cas": s["cas"], "profil": s["profil"]})

    # 2) copies complètes par élève Haiku → un exemple par question traitée, avec les réponses précédentes
    fiches = {}
    for l in gzip.open(ROOT / "data" / "eleves" / "fiches_eleves.jsonl.gz", "rt", encoding="utf-8"):
        fi = json.loads(l)
        fiches[fi["fiche_id"]] = fi
    for f in sorted(glob.glob(str(ROOT / "data" / "copies_eleves" / "eleves_*.json"))):
        try:
            items = json.load(open(f, encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        for it in items:
            fi = fiches.get(f"{it.get('eleve_id')}__{it.get('exercice_id')}")
            if not fi:
                continue
            rep, just, prec = it.get("reponses") or {}, it.get("justifications") or {}, []
            for fq in fi["questions"]:
                q = fq["question_id"]
                texte = str(rep.get(q, ""))
                if fq["cas"] == "non_traitee" or not texte.strip():
                    continue  # question laissée vide : triviale, exclue
                if not propre(texte) or any(c["id"] not in (just.get(q) or {}) for c in fq["criteres"]):
                    rejets["copie élève invalide"] += 1
                else:
                    ajouter("haiku_eleve", f"{fi['fiche_id']}__{q}", fi["exercice_id"], q, texte, fq["criteres"],
                            just.get(q), contexte="\n".join(prec[-4:]) or None,
                            meta={"cas": fq["cas"], "eleve_id": fi["eleve_id"]})
                prec.append(f"{q} : {texte.strip()[:400]}")

    # 3) pilote Qwen/Ministral v2 gardé au contrôle aveugle
    g = ROOT / "data" / "generated_pilote_v2"
    copies = {r["spec_id"]: r for r in P.read_jsonl(g / "copies.jsonl")}
    justifs = {r["spec_id"]: r for r in P.read_jsonl(g / "justifs.jsonl")}
    for r in P.read_jsonl(g / "qc.jsonl"):
        sid = r["spec_id"]
        if not r.get("ok") or sid not in copies or sid not in specs:
            continue
        s = specs[sid]
        parsed = P.extract_json(justifs.get(sid, {}).get("sortie_brute", "")) or {}
        jmap = {c.get("id"): c.get("justification", "") for c in parsed.get("criteres", []) if isinstance(c, dict)}
        if any(not jmap.get(c["id"]) for c in s["criteres"]):
            rejets["pilote v2 sans justification"] += 1
            continue
        ajouter("pilote_v2", sid + "__v2", s["exercice_id"], s["question_id"], copies[sid]["copie"], s["criteres"], jmap,
                meta={"cas": s["cas"], "profil": s["profil"], "generateur": s["generateur"]})

    out = ROOT / "data" / "final"
    out.mkdir(parents=True, exist_ok=True)
    for nom, rows in sorted(lignes.items()):
        random.Random(nom).shuffle(rows)
        P.write_jsonl(out / f"{nom}.jsonl", rows)
    print("Rejets :", dict(rejets))
    for nom, rows in sorted(lignes.items()):
        src = collections.Counter(r["meta"]["source"] for r in rows)
        exs = len({r["meta"]["exercice_id"] for r in rows})
        notes = [r["meta"]["note"] / r["meta"]["note_max"] for r in rows if r["meta"]["note_max"]]
        print(f"{nom:11s} {len(rows):6d} exemples, {exs:2d} exercices, note relative moyenne {sum(notes) / len(notes):.2f} — {dict(src)}")
    print("Exercices de test :", sorted(test_ex), "\nExercices de validation :", sorted(val_ex))


if __name__ == "__main__":
    main()
