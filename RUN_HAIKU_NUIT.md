# Génération de nuit : copies d'élèves par sous-agents Claude Haiku

Instructions pour une session Claude Code (cloud) lancée sur ce dépôt. Objectif : rédiger les copies des
180 lots de `data/batches_haiku_nuit/` (8 992 fiches) avec des sous-agents **Haiku**, en sauvegardant au fur
et à mesure dans le dépôt. Le travail est **reprenable** : un lot dont la sortie existe déjà est sauté.

## Procédure

1. Liste les lots à faire : `nuit_XXX.md` dans `data/batches_haiku_nuit/` dont le fichier
   `data/copies_haiku/nuit_XXX.json` n'existe pas encore (commande : `python3 scripts/lots_restants.py`).
2. Traite-les par **vagues de 10 lots en parallèle** : pour chaque lot, lance un sous-agent avec l'outil Agent,
   `model: "haiku"`, `subagent_type: "general-purpose"`, et ce prompt (remplace XXX) :

   > Lis entièrement le fichier "data/batches_haiku_nuit/nuit_XXX.md" (chemin relatif à la racine du dépôt,
   > ton répertoire de travail) avec l'outil Read, puis suis exactement ses consignes : rédige une copie
   > d'élève + justifications pour chacune de ses fiches et écris le fichier JSON de sortie indiqué dans le
   > lot (avec Write, éventuellement complété par Edit). N'utilise aucun autre fichier ; n'exécute aucun
   > script. Vérifie à la fin que le JSON est une liste valide contenant toutes les fiches. Termine par un
   > compte rendu d'une ligne : nombre de copies écrites, nombre d'ajustements.

3. À la fin de chaque vague :
   - `python3 scripts/check_haiku.py` (contrôle : JSON valide, fiches présentes, pas de LaTeX) ;
   - si un fichier de sortie est un JSON invalide, supprime-le (il sera refait à la vague suivante) ;
   - `git add data/copies_haiku && git commit -m "copies Haiku : vague N" && git push`.
4. Recommence jusqu'à ce qu'il ne reste plus aucun lot, puis écris un bilan dans `data/copies_haiku/BILAN_NUIT.md`
   (nombre de copies valides, ajustements, problèmes rencontrés, tokens consommés si connus), commit et push.

## Règles
- Ne modifie AUCUN autre fichier du dépôt (ni les lots, ni les scripts, ni les grilles).
- Si la limite d'usage est atteinte ou si les agents échouent en série : commit + push de ce qui est fait,
  note-le dans `BILAN_NUIT.md`, et arrête-toi proprement. Le travail reprendra plus tard au même endroit.
- N'utilise que des sous-agents Haiku pour la rédaction (pas de modèle plus gros : quota).
- Ne lis JAMAIS toi-même les fichiers de lots (`data/batches_haiku_nuit/*.md`) ni les copies produites : seuls les
  sous-agents Haiku les lisent. Ton rôle se limite à lancer les agents, exécuter les scripts, et faire commit/push
  (lire un lot coûte ~17 000 tokens d'un modèle plus cher, ×180 lots).
- Les sous-agents tournent en arrière-plan : attends leurs notifications de fin avant de passer à l'étape 3.
