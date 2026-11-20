# Correcteur de copies — génération du dataset de notation

Dataset synthétique pour fine-tuner un petit modèle open source (Qwen3-4B…) à **noter une réponse d'élève selon une grille**, à partir de 60 exercices de bac de physique-chimie (Labolycée).

Principe : **la note est fixée avant que la copie soit rédigée.** Une fiche indique quels critères la copie réussit ou rate, et quelle erreur commettre. Un LLM open source rédige la copie qui correspond. Un autre modèle la recorrige à l'aveugle pour contrôler la qualité.

```
30 exercices ──► grilles (data/exercices/*.json) ──► fiches (make_specs.py) ──► Kaggle : copies → justifications → recorrection aveugle
                                                                                        │
                       data/final/{train,val,test_synth}.jsonl ◄── build_dataset.py ◄── qc.py
```

## Contenu

| Chemin | Rôle |
|---|---|
| `data/raw/labolycee/` | PDF des sujets et corrigés et leur texte extrait. **Usage personnel uniquement, ne pas redistribuer** |
| `data/exercices/*.json` | 60 grilles : contexte, questions, corrigé, critères (points et nature), erreurs typiques, tolérances, méthodes alternatives |
| `data/copies_claude/lot1.json`, `lot2.json` | 60 copies (une par exercice) rédigées par Claude avec leurs justifications. Exemples de référence, à relire |
| `data/generated_claude/` | Ces 60 copies au format du pipeline (version propre, version OCR, contrôle qualité, mini-dataset) |
| `data/grilles_recap.md` | Toutes les grilles dans un document lisible, **à valider** |
| `config/profils.json` | 4 profils d'élèves (probabilité de réussite par nature de critère, style d'écriture) |
| `config/erreurs_generiques.json` | Typologie d'erreurs par nature de critère et défauts de forme qui ne coûtent pas de points |
| `config/generation.json` | Nombre de copies, répartition des cas, équilibrage des notes, bruit OCR, découpage par exercice, seuils du contrôle qualité |
| `prompts/` | Prompts de rédaction, de justification et du correcteur. Le prompt du correcteur est **identique** à l'entraînement et à l'usage réel |
| `scripts/` | `validate_exercices.py`, `recap_grilles.py`, `make_specs.py`, `pack_kaggle.py`, `run_stage.py` (vLLM), `qc.py`, `build_dataset.py`, `add_ocr_noise.py`, `pipeline.py` (fonctions communes) |
| `notebooks/generation_kaggle.ipynb` | Notebook Kaggle qui enchaîne les 3 étapes de génération |

Chiffres : 60 exercices (35 de physique, 25 de chimie), 590 questions dont **562 textuelles** (les questions de schéma ou de tracé sont exclues), 1 344 critères. Avec 18 copies par question, on obtient **10 116 fiches**. On a privilégié la diversité des sujets plutôt que le nombre de copies par question.

**Point de vigilance (fiches incohérentes).** Les critères d'une même question sont tirés indépendamment, alors qu'ils dépendent souvent les uns des autres : par exemple « formule fausse » mais « résultat juste ». Environ 10 % des fiches standard sont potentiellement incohérentes. Deux protections sont en place :
- la règle 3 bis du prompt de rédaction (rater le critère par omission plutôt que contredire un critère réussi) ;
- le rejet par la recorrection à l'aveugle.

Amélioration possible : ajouter un champ `depend_de` aux critères pour que `make_specs.py` ne tire que des combinaisons cohérentes.

## Marche à suivre

### Étape 1 : valider les grilles (toi, environ 1 à 2 h)
Ouvre `data/grilles_recap.md`. Corrige directement les fichiers `data/exercices/<id>.json` si besoin, puis :
```bash
python3 scripts/validate_exercices.py   # contrôle les sommes de points, les identifiants et les natures
python3 scripts/recap_grilles.py        # régénère le récapitulatif
```
Points à vérifier en priorité :
- les valeurs **lues sur des figures** que je n'ai pas pu voir et que j'ai reprises du corrigé (par exemple t1/2 ≈ 6 500 s, VE = 8,8 mL) ;
- l'exercice `controle-d-un-medicament`, dont le corrigé était incomplet (je l'ai complété) ;
- la **répartition des points par question** : les corrigés Labolycée ne donnent que le total de l'exercice, c'est donc moi qui ai réparti les points.

### Étape 2 : générer les fiches (local, quelques secondes)
```bash
python3 scripts/make_specs.py --n 2 --out data/specs_pilote.jsonl   # pilote : 1 124 fiches
python3 scripts/make_specs.py                                       # complet : 10 116 fiches
python3 scripts/pack_kaggle.py                                      # → dist/correcteur-data.zip
```

### Étape 3 : préparer Kaggle (une seule fois)
1. Crée un compte sur kaggle.com et **vérifie ton numéro de téléphone**, sinon tu n'as accès ni au GPU ni à Internet.
2. *Datasets → New Dataset* : téléverse `dist/correcteur-data.zip` et nomme-le `correcteur-data`. Après chaque modification des grilles ou des fiches, ajoute une nouvelle version du dataset.
3. *Code → New Notebook → File → Import Notebook* : importe `notebooks/generation_kaggle.ipynb`.
4. Dans le notebook : *Settings → Accelerator : GPU T4 ×2*, *Internet : On*, puis *Add Input → correcteur-data*.

### Étape 3 bis (facultative) : copies rédigées à la main ou par Claude
```bash
python3 scripts/echantillon_par_exercice.py --out data/specs_echantillon_lotN.jsonl   # une fiche par exercice, cas variés
# rédiger les copies dans data/copies_claude/lotN.json (format : voir lot1.json), puis :
python3 scripts/importer_copies_manuelles.py data/copies_claude/lot*.json --out data/generated_claude
python3 scripts/qc.py --gen data/generated_claude
```
Ces copies servent d'exemples de référence. On peut les relire, les montrer en entretien ou les ajouter en exemples dans le prompt du rédacteur open source.

### Étape 4 : pilote (Kaggle, environ 30 à 60 min de GPU)
Avec `SPECS = "data/specs_pilote.jsonl"`, exécute toutes les cellules, télécharge `resultats.zip`, puis en local :
```bash
mkdir -p data/generated && unzip -o resultats.zip -d data/generated
python3 scripts/qc.py
```
Lis `data/generated/revue_humaine.md` et une vingtaine de copies. Les questions à se poser :
- les copies ont-elles l'air écrites par des lycéens ?
- respectent-elles leur fiche ?
- le taux de rejet du contrôle qualité est-il raisonnable (moins de 25 %) ?

Si ce n'est pas le cas, ajuste `prompts/generation_copie.txt` ou `config/profils.json`, refais le paquet et relance. **Supprime alors `copies.jsonl` dans `/kaggle/working`**, sinon les anciennes copies sont réutilisées.

### Étape 5 : génération complète (Kaggle, environ 5 à 8 h de GPU, à confirmer avec le pilote)
Passe `SPECS = "data/specs.jsonl"` puis *Save Version → Save & Run All (Commit)* : le calcul tourne en arrière-plan (12 h maximum par session, 30 h par semaine).
- Les fiches déjà traitées sont sautées, y compris celles du pilote.
- Si 12 h ne suffisent pas, découpe le travail avec `EXTRA = "--shard 0/2"`, puis `"--shard 1/2"` dans une autre session. Fusionne ensuite les fichiers `.jsonl` (simple concaténation).

### Étape 6 : contrôle qualité et assemblage (local)
```bash
python3 scripts/qc.py             # verdict par copie et accord avec le correcteur aveugle
python3 scripts/build_dataset.py  # → data/final/train.jsonl, val.jsonl, test_synth.jsonl
```
Remplis l'échantillon `revue_humaine.md` (OK ou KO). Le **taux de KO** est l'estimation du bruit sur les labels, un chiffre à citer en entretien.

### Étape 7 : fine-tuning (étape suivante)
`train.jsonl` est au format `{"messages": [...]}`, que SFTTrainer d'Unsloth ou de TRL accepte directement. On évalue sur `val`, puis sur **de vraies copies notées par un prof**. Le jeu `test_synth` ne sert qu'à mesurer l'écart entre données synthétiques et réelles.

## Choix de conception (à défendre en entretien)
- **Labels fixés par construction** : le LLM rédige mais ne note jamais. Les justifications sont rédigées avec les points imposés, et le script réécrit les points de toute façon.
- **Critères binaires et atomiques** : 0 ou la totalité des points. Le crédit partiel vient du découpage de la question en critères, ce qui rend la notation plus reproductible et plus facile à évaluer (accord par critère).
- **Équilibrage des notes** : la note cible est tirée uniformément par tranche parmi les notes atteignables, avec un poids réduit pour 0 et la note maximale. Il reste des extrêmes, parce que 132 questions n'ont que 2 critères.
- **Cas difficiles** : réponse juste mais mal rédigée (qui ne doit rien coûter), méthode alternative, résultat sans justification, hors sujet, abandon.
- **Deux générateurs** (Qwen3-14B et Ministral-3-8B), pour que le modèle n'apprenne pas le style d'un seul LLM.
- **Contrôle qualité par un modèle d'une autre famille**, qui recorrige à l'aveugle les copies bruitées.
- **Bruit OCR simulé** sur 70 % des copies (CER réglable dans `config/generation.json` ; mets le CER mesuré sur ton OCR).
- **Séparation par exercice** : val et test_synth ne contiennent que des sujets jamais vus à l'entraînement.
- **100 % open source (Apache 2.0)** : pas de question de conditions d'utilisation, et les données ne quittent pas l'environnement.

## Dépannage
- *`bfloat16 is only supported on GPUs with compute capability ≥ 8.0`* : vérifie `dtype="half"` dans `scripts/run_stage.py` (déjà le cas).
- *Ministral ne se charge pas* (version de vLLM) : utilise `--model qwen25` pour la rédaction et pour la recorrection aveugle.
- *Manque de mémoire GPU* : baisse `max_model_len` (3072) ou `gpu_memory_utilization` (0.85) dans `MODELS`.
- *vLLM récent incompatible avec le T4* : installe une version antérieure, par exemple `pip install "vllm==0.10.2"` (non testé).
