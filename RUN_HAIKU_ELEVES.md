# Génération des copies complètes par élève (sous-agents Claude Haiku)

200 élèves fictifs (`data/eleves/eleves.json`) × 60 exercices = 12 000 copies complètes (une copie = toutes les
questions d'un exercice, rédigées par le même élève, avec report d'erreur). Les fiches (vérité terrain des notes) sont
dans `data/eleves/fiches_eleves.jsonl.gz`. Les lots (~1 600) ne sont PAS versionnés : on les régénère à l'identique.
Le travail est **reprenable** : un lot dont la sortie existe déjà est sauté.

## Procédure
0. `git pull --rebase`, puis `python3 scripts/make_batches_eleves.py` (régénère les lots dans
   `data/batches_haiku_eleves/`, déterministe). Ne commite pas ces lots (ils sont dans .gitignore).
   Vérifie que `git status --short data/eleves` ne montre AUCUNE modification (sinon arrête-toi et signale-le dans
   le bilan : les fiches auraient changé).
1. `python3 scripts/check_eleves.py --restants --max 20` donne les 20 prochains lots à faire, dans l'ordre de priorité
   (les premiers lots couvrent tous les exercices : une génération interrompue reste équilibrée).
2. Lance ces lots en **vague de 20 sous-agents en parallèle** : outil Agent, `model: "haiku"`,
   `subagent_type: "general-purpose"`, avec ce prompt (remplace XXXX) :

   > Lis entièrement le fichier "data/batches_haiku_eleves/eleves_XXXX.md" (chemin relatif à la racine du dépôt, ton
   > répertoire de travail) avec l'outil Read, puis suis exactement ses consignes : rédige les réponses de chaque élève
   > à chaque question + les justifications, et écris le fichier JSON de sortie indiqué dans le lot (avec Write,
   > éventuellement complété par Edit). N'utilise aucun autre fichier ; n'exécute aucun script. Vérifie à la fin que le
   > JSON est une liste valide contenant tous les élèves du lot. Termine par un compte rendu d'une ligne : nombre
   > d'élèves écrits, nombre d'ajustements, nombre de reports d'erreur.

3. Quand les 20 notifications de fin sont arrivées :
   - `python3 scripts/check_eleves.py --supprimer-invalides` (les JSON illisibles seront refaits) ;
   - `git add data/copies_eleves && git commit -m "copies élèves : vague N" && git pull --rebase && git push`.
4. Recommence à l'étape 1 jusqu'à 0 lot restant. Toutes les 10 vagues, ajoute une ligne d'avancement dans
   `data/copies_eleves/BILAN_ELEVES.md` (lots faits, copies valides, heure) et commite-la avec la vague.
5. À la fin (ou à l'arrêt) : `python3 scripts/check_eleves.py`, puis complète `BILAN_ELEVES.md` (copies valides,
   reports d'erreur, ajustements, problèmes rencontrés), commit + pull --rebase + push.

## Règles
- Ne lis JAMAIS toi-même les lots (`data/batches_haiku_eleves/*.md`) ni les sorties : seuls les sous-agents Haiku
  les lisent (coût). Ton rôle : lancer les agents, exécuter les scripts, commit/push.
- Ne modifie aucun autre fichier du dépôt (ni scripts, ni élèves, ni fiches, ni grilles).
- N'utilise que des sous-agents Haiku pour la rédaction.
- Une autre session peut pousser dans le dépôt en même temps (autres dossiers) : toujours `git pull --rebase` avant
  `git push` ; en cas de conflit sur un fichier qui n'est pas dans `data/copies_eleves/`, garde la version distante.
- Si la limite d'usage est atteinte ou si les agents échouent en série : commit + push de ce qui est fait, note-le
  dans `BILAN_ELEVES.md` et arrête-toi proprement. Le travail reprendra plus tard au même endroit.
