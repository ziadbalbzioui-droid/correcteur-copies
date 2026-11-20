"""Bibliothèque commune du pipeline de génération de données (stdlib uniquement).

Utilisée en local (make_specs.py, qc.py, build_dataset.py) ET dans le notebook Kaggle,
pour que les prompts et les formats soient strictement identiques partout.
"""
import json
import pathlib
import random
import re
from typing import Optional

# --------------------------------------------------------------------------- #
# Chargement
# --------------------------------------------------------------------------- #


def load_json(path):
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))


def read_jsonl(path):
    path = pathlib.Path(path)
    if not path.exists():
        return []
    out = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def write_jsonl(path, rows, mode="w"):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open(mode, encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def load_exercises(root):
    root = pathlib.Path(root)
    return {p.stem: load_json(p) for p in sorted((root / "data" / "exercices").glob("*.json"))}


def get_question(exercises, ex_id, q_id):
    ex = exercises[ex_id]
    for q in ex["questions"]:
        if q["id"] == q_id:
            return ex, q
    raise KeyError(f"{ex_id}/{q_id}")


def load_prompts(root):
    d = pathlib.Path(root) / "prompts"
    return {p.stem: p.read_text(encoding="utf-8") for p in d.glob("*.txt")}


# --------------------------------------------------------------------------- #
# Formatage
# --------------------------------------------------------------------------- #


def fmt_pts(x):
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def render(template, **kw):
    out = template
    for k, v in kw.items():
        out = out.replace("{{" + k + "}}", str(v))
    missing = re.findall(r"\{\{(\w+)\}\}", out)
    if missing:
        raise ValueError(f"Variables non remplies dans le prompt : {missing}")
    return out


CONSIGNES_CAS = {
    "standard": "Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.",
    "parfait": "Copie entièrement juste et bien rédigée.",
    "methode_alternative": "L'élève répond juste mais par une méthode différente de celle du corrigé : {alt}. Tous les critères doivent être satisfaits par cette autre méthode.",
    "juste_mal_redige": "Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.",
    "resultat_sans_justification": "L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.",
    "hors_sujet": "L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.",
    "abandon": "L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.",
}


def criteres_fiche(spec):
    """Pour un critère RATÉ, on n'écrit PAS « attendu : <bonne réponse> » (le générateur avait tendance à la
    recopier) : on dit explicitement ce qui ne doit pas apparaître, puis l'erreur à commettre à la place."""
    lignes = []
    for c in spec["criteres"]:
        if c["valide"]:
            lignes.append(f"- {c['id']} ({fmt_pts(c['points'])} pt) [VALIDÉ] la copie doit contenir clairement : {c['attendu']}")
        else:
            ligne = (f"- {c['id']} ({fmt_pts(c['points'])} pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : "
                     f"{c['attendu']}")
            if c.get("erreur"):
                ligne += f"\n    → à la place, l'élève commet cette erreur : {c['erreur']}"
            lignes.append(ligne)
    return "\n".join(lignes)


def load_exemples(root):
    """Copies de référence (data/copies_claude/lot*.json) jointes à leurs fiches (data/specs_echantillon*.jsonl)."""
    root = pathlib.Path(root)
    specs = {}
    for f in sorted((root / "data").glob("specs_echantillon*.jsonl")):
        specs.update({s["spec_id"]: s for s in read_jsonl(f)})
    out = []
    for f in sorted((root / "data" / "copies_claude").glob("lot*.json")):
        for item in json.loads(f.read_text(encoding="utf-8")):
            if item["spec_id"] in specs:
                out.append({"spec": specs[item["spec_id"]], "copie": item["copie"]})
    return out


def pick_exemples(spec, exemples, k=2):
    """Choisit k copies de référence : même cas en priorité, puis même profil, jamais le même exercice."""
    pool = [e for e in exemples if e["spec"]["exercice_id"] != spec["exercice_id"]]
    rng = random.Random("ex|" + spec["spec_id"])
    rng.shuffle(pool)
    pool.sort(key=lambda e: (e["spec"]["cas"] != spec["cas"], e["spec"]["profil"] != spec["profil"]))
    return pool[:k]


def exemples_text(spec, exemples, exercises):
    chosen = pick_exemples(spec, exemples)
    if not chosen:
        return ""
    blocs = ["=== EXEMPLES DE COPIES BIEN RÉALISÉES (sur d'autres sujets, pour le ton et la précision) ==="]
    for i, e in enumerate(chosen, 1):
        s = e["spec"]
        _, q = get_question(exercises, s["exercice_id"], s["question_id"])
        etats = ", ".join(f"{c['id']} {'VALIDÉ' if c['valide'] else 'RATÉ'}" for c in s["criteres"])
        blocs.append(f"Exemple {i} — profil {s['profil']}, situation {s['cas']}, critères : {etats}\n"
                     f"Question : {q['enonce']}\nCopie :\n{e['copie']}\n")
    return "\n".join(blocs) + "\n"


def build_generation_messages(spec, exercises, profils, prompts, exemples=None):
    ex, q = get_question(exercises, spec["exercice_id"], spec["question_id"])
    prof = profils["profils"][spec["profil"]]
    mn, mx = prof["mots"]
    if "Résolution de problème" in q["enonce"]:
        mn, mx = mn * 2, mx * 2
    if spec["cas"] in ("abandon",):
        mn, mx = 2, 15
    consigne = CONSIGNES_CAS[spec["cas"]].format(alt=spec.get("methode_alternative") or "")
    defauts = "\n".join(f"- {d}" for d in spec["defauts_forme"]) or "- aucun"
    content = render(
        prompts["generation_copie"],
        titre=ex["titre"], contexte=ex["contexte"], question_id=q["id"], points=fmt_pts(q["points"]),
        enonce=q["enonce"], corrige=q["corrige"], profil_style=prof["style"], mots_min=mn, mots_max=mx,
        consigne_cas=consigne, criteres_fiche=criteres_fiche(spec), defauts_forme=defauts,
        exemples=exemples_text(spec, exemples or [], exercises),
    )
    return [{"role": "user", "content": content}]


def grille_text(q):
    return "\n".join(f"- {c['id']} ({fmt_pts(c['points'])} pt) : {c['attendu']}" for c in q["criteres"])


def grader_user_text(ex, q, copie, prompts):
    return render(
        prompts["correcteur_user"],
        titre=ex["titre"], contexte=ex["contexte"], question_id=q["id"], points=fmt_pts(q["points"]),
        enonce=q["enonce"], corrige=q["corrige"], grille=grille_text(q),
        tolerances="; ".join(q["tolerances"]) or "aucune",
        alternatives="; ".join(q["alternatives"]) or "aucune",
        copie=copie.strip() or "(copie vide)",
    )


def build_grader_messages(exercises, ex_id, q_id, copie, prompts):
    ex, q = get_question(exercises, ex_id, q_id)
    return [
        {"role": "system", "content": prompts["correcteur_system"].strip()},
        {"role": "user", "content": grader_user_text(ex, q, copie, prompts)},
    ]


def decision_text(spec):
    lignes = []
    for c in spec["criteres"]:
        pts = c["points"] if c["valide"] else 0
        raison = "accordé" if c["valide"] else f"refusé ({c['erreur']})" if c.get("erreur") else "refusé"
        lignes.append(f"- {c['id']} : {fmt_pts(pts)} / {fmt_pts(c['points'])} pt — {raison}")
    lignes.append(f"Note : {fmt_pts(spec['note_cible'])} / {fmt_pts(spec['note_max'])}")
    return "\n".join(lignes)


def squelette_json(spec):
    """Squelette JSON à compléter : force la présence de TOUS les critères (le pilote v1 en oubliait 40 %)."""
    crit = ", ".join(
        f'{{"id": "{c["id"]}", "points": {c["points"] if c["valide"] else 0}, "justification": "..."}}'
        for c in spec["criteres"])
    note = round(sum(c["points"] for c in spec["criteres"] if c["valide"]), 2)
    return f'{{"criteres": [{crit}], "note": {note}, "commentaire": "..."}}'


def build_justification_messages(spec, exercises, copie, prompts):
    ex, q = get_question(exercises, spec["exercice_id"], spec["question_id"])
    content = render(
        prompts["justification"],
        entree_correcteur=grader_user_text(ex, q, copie, prompts), decision=decision_text(spec),
        squelette=squelette_json(spec), n_criteres=len(spec["criteres"]),
    )
    return [{"role": "user", "content": content}]


# --------------------------------------------------------------------------- #
# Nettoyage / parsing des sorties LLM
# --------------------------------------------------------------------------- #

_THINK = re.compile(r"<think>.*?</think>", re.S)


def strip_think(text):
    return _THINK.sub("", text or "").strip()


def clean_copy(text):
    t = strip_think(text)
    t = re.sub(r"^```[a-z]*\n?|\n?```$", "", t.strip())
    t = re.sub(r"^(copie( de l'élève)?|réponse( de l'élève)?)\s*:\s*", "", t, flags=re.I)
    t = t.strip().strip('"«»').strip()
    return t


def extract_json(text) -> Optional[dict]:
    t = strip_think(text)
    t = re.sub(r"```(?:json)?", "", t)
    start = t.find("{")
    while start != -1:
        depth = 0
        for i in range(start, len(t)):
            if t[i] == "{":
                depth += 1
            elif t[i] == "}":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(t[start:i + 1])
                    except json.JSONDecodeError:
                        break
        start = t.find("{", start + 1)
    return None


def target_from_justification(spec, parsed) -> Optional[dict]:
    """Construit la sortie cible en IMPOSANT les points de la fiche (le LLM ne décide pas la note)."""
    if not parsed or not isinstance(parsed.get("criteres"), list):
        return None
    by_id = {str(c.get("id")): c for c in parsed["criteres"] if isinstance(c, dict)}
    crit = []
    for c in spec["criteres"]:
        j = by_id.get(c["id"], {}).get("justification")
        if not j or not str(j).strip():
            return None
        crit.append({"id": c["id"], "points": c["points"] if c["valide"] else 0, "justification": str(j).strip()})
    commentaire = str(parsed.get("commentaire") or "").strip()
    if not commentaire:
        return None
    return {"criteres": crit, "note": round(sum(c["points"] for c in crit), 2), "commentaire": commentaire}


def note_from_grader(parsed, q) -> Optional[dict]:
    """Normalise une sortie de correcteur (aveugle ou modèle évalué) : points ramenés à 0 ou max."""
    if not parsed or not isinstance(parsed.get("criteres"), list):
        return None
    maxi = {c["id"]: c["points"] for c in q["criteres"]}
    pts = {}
    for c in parsed["criteres"]:
        if not isinstance(c, dict) or c.get("id") not in maxi:
            continue
        try:
            v = float(str(c.get("points", 0)).replace(",", "."))
        except ValueError:
            v = 0.0
        pts[c["id"]] = maxi[c["id"]] if v >= maxi[c["id"]] / 2 else 0.0
    for cid in maxi:
        pts.setdefault(cid, 0.0)
    return {"points": pts, "note": round(sum(pts.values()), 2)}


# --------------------------------------------------------------------------- #
# Bruit OCR
# --------------------------------------------------------------------------- #

_CONFUSIONS = {
    "a": "o", "o": "a", "e": "c", "c": "e", "n": "m", "m": "n", "u": "v", "v": "u", "l": "1", "1": "l",
    "I": "l", "0": "O", "O": "0", "5": "S", "S": "5", "2": "z", "z": "2", "8": "B", "B": "8", "6": "b",
    "g": "q", "q": "g", "t": "f", "f": "t", "r": "n", "h": "b", ",": ".", ".": ",", "×": "x", "x": "×",
    "é": "e", "è": "e", "ê": "e", "à": "a", "ç": "c", "ù": "u", "â": "a", "î": "i", "ô": "o",
    "7": "1", "9": "g", "4": "A", "s": "5", "i": "l", "=": "-", "+": "t", "√": "V",
}
_MULTI = [("rn", "m"), ("m", "rn"), ("cl", "d"), ("d", "cl"), ("li", "h"), ("vv", "w")]


def add_ocr_noise(text, cer, rng: random.Random):
    """Simule des erreurs de reconnaissance d'écriture au taux d'erreur caractère `cer`."""
    if cer <= 0 or not text:
        return text
    # Les espaces ne sont jamais modifiés : on compense pour que le CER global ≈ cer.
    frac = sum(ch not in " \n" for ch in text) / len(text)
    p = min(1.0, cer / max(frac, 1e-6) * 1.05)
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch in " \n" or rng.random() >= p:
            out.append(ch)
            i += 1
            continue
        r = rng.random()
        done = False
        if r < 0.15:
            for src, dst in _MULTI:
                if text.startswith(src, i):
                    out.append(dst)
                    i += len(src)
                    done = True
                    break
        if done:
            continue
        if r < 0.70 and ch in _CONFUSIONS:
            out.append(_CONFUSIONS[ch])
        elif r < 0.85:
            pass  # suppression
        elif r < 0.95:
            out.append(ch + ch)  # doublement
        else:
            out.append(ch + " ")  # espace parasite
        i += 1
    return "".join(out)


def char_error_rate(ref, hyp):
    """CER = distance d'édition / longueur de la référence (pour vérifier le bruit simulé)."""
    if not ref:
        return 0.0 if not hyp else 1.0
    prev = list(range(len(hyp) + 1))
    for i, a in enumerate(ref, 1):
        cur = [i]
        for j, b in enumerate(hyp, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a != b)))
        prev = cur
    return prev[-1] / len(ref)
