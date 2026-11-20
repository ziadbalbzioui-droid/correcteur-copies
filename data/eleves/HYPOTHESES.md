# Population d'élèves fictifs : hypothèses et sources

200 élèves de terminale, spécialité physique-chimie (`eleves.json`), générés par `scripts/make_eleves.py` (v2). Les
fiches de copies complètes (`fiches_eleves.jsonl.gz`, 200 élèves × 60 exercices) sont tirées par
`scripts/make_batches_eleves.py`. Tout est déterministe.

## Ce qui est calé sur des données réelles
| Repère | Valeur réelle | Population simulée |
|---|---|---|
| Moyenne en spécialité physique-chimie, bac 2025 (Depp, environ 120 000 candidats) | 11,8/20 | 11,8/20 (sujets complets) |
| Quartiles des notes | environ 9 et 15 | 8,8 et 15,0 |
| Élèves avec un trouble « dys » | 6 à 8 % (chiffre le plus cité) | 7 % |

Sources :
- notes finales 2025 : [L'Étudiant](https://www.letudiant.fr/lycee/les-specialites-les-moins-suivies-offrent-de-meilleurs-resultats-au-bac.html), [Averroes](https://blog.averroes-elearning.com/notes-bac-general-2025-dispersion-specialites/), [Depp, résultats du bac 2025](https://www.education.gouv.fr/sites/default/files/document/r-sultats-et-notes-au-baccalaur-at---session-de-juin-2025-478598.pdf) ;
- dispersion plus forte à l'épreuve terminale : [Depp, avril 2025](https://www.education.gouv.fr/sites/default/files/2025-04/moyennes-de-contr-le-continu-et-r-sultats-aux-preuves-terminales-du-baccalaur-at-g-n-ral-439515.pdf) ;
- troubles dys : [question parlementaire](https://questions.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE15784.pdf).

Choix de calibrage : on vise les notes **finales** (11,8). Les notes brutes, avant harmonisation, sont plus basses :
un témoignage d'enseignant cite 9,6 de moyenne pour un jour d'épreuve, mais aucun chiffre national n'existe. Le
calibrage tient dans deux constantes, `INTERCEPT` et `IMPASSE_BASE` (`make_batches_eleves.py`). Pour viser une moyenne
brute d'environ 10/20, on passe à `INTERCEPT = 0.5` et `IMPASSE_BASE = -3.6`.

## Modèle de réussite (type IRT)
P(critère validé) = σ( c + base[nature] + θ + maîtrise[chapitre] + aptitude[nature] − difficulté[question]
                       + forme du jour + fil de l'exercice + bruit ), avec :
- **θ ~ N(0, 1)** : niveau général. Les étiquettes (en grande difficulté, fragile, moyen, assez bon, bon, très bon)
  correspondent aux quantiles 10/30/60/80/92 % et ne servent qu'aux statistiques. Le rédacteur Haiku ne les voit jamais.
- **Maîtrise par chapitre ~ N(0 ; 0,5)**, sur 11 chapitres : on peut réussir la mécanique et ne pas avoir révisé le nucléaire.
- **Aptitude par nature de critère ~ N(0 ; 0,3)** : calcul, raisonnement, lecture de document…
- **Difficulté de la question** (hypothèse, sans données réelles de réussite par question) :
  - plus difficile en fin d'exercice : +0,7 entre la première et la dernière question ;
  - consigne de restitution (« donner », « nommer », « définir »…) : −0,4 ;
  - « montrer », « établir », « proposer », « estimer » : +0,3 ;
  - résolution de problème : +0,9 ;
  - 4 critères ou plus : +0,3 ;
  - question de Python : +0,4 ;
  - plus un aléa propre à chaque question, N(0 ; 0,35).
- **Forme du jour ~ N(0 ; 0,3)** par exercice. **Fil de l'exercice** : un effet AR(1) d'une question à la suivante
  (un élève qui perd le fil a du mal à la question suivante).
- **Erreurs récurrentes** (1 à 2 par élève) : plutôt des erreurs de notions chez les élèves faibles, plutôt des
  étourderies chez les bons. Pour un critère raté, un élève de θ > 0,5 commet une étourderie une fois sur deux
  (valeur mal recopiée, arrondi trop tôt, conversion oubliée…). Ce sont les erreurs les plus difficiles à repérer pour
  un correcteur.

## Impasses et cas particuliers
- **Question laissée vide** (environ 9 % des réponses) : la probabilité augmente en fin d'exercice, pour les questions
  difficiles par rapport au niveau de l'élève, pour les résolutions de problème et pour les élèves lents ou faibles.
  Hypothèse : aucun chiffre national n'est disponible.
- **Hors-sujet** : environ 0,8 %, seulement chez les élèves sous la moyenne. **Résultat sans démarche** : environ 2 %.
  **Méthode alternative** : quand la grille en prévoit une.

## Écriture : lien avec le niveau, réaliste mais faible
Chaque trait est tiré d'une variable latente z = ρθ + √(1−ρ²)ε, puis découpé selon des proportions fixées.

| Trait | ρ avec θ (hypothèse) | Proportions |
|---|---|---|
| Orthographe | 0,35 | 22 % impeccable, 40 % quelques fautes, 30 % nombreuses, 8 % très fautive |
| Longueur | 0,30 | 22 % développée, 38 % normale, 28 % concise, 12 % très concise |
| Soin | 0,15 | 15 % très soigné, 30 % soigné, 35 % ordinaire, 20 % brouillon |
| Numérotation, notation des puissances, structure, tics, accents | 0 | indépendants |

Ces corrélations ne sont pas nulles, parce que dans la réalité les élèves faibles écrivent en moyenne moins et font
plus de fautes. Elles restent faibles : il y a beaucoup de copies soignées et fausses, et de copies brouillonnes et justes.

Ton hésitant : 8 %, sans lien avec le niveau. Particularités : dyslexie 7 %, élève allophone 3 %, élève qui travaille
au brouillon 3 %, élève lent 4 %. La lenteur ne change que les impasses ; elle n'est pas transmise au rédacteur.

## Limites connues
- La difficulté des questions est estimée par des règles, pas mesurée. Avec de vraies copies notées, on estimerait
  θ et les difficultés (modèle de Rasch).
- Les ρ de l'écriture sont des hypothèses, à vérifier sur de vraies copies.
- 200 profils rédigés par un seul modèle (Haiku) restent moins variés que de vrais élèves.
