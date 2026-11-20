# Lot 017 — rédaction de copies d'élèves (physique-chimie, terminale)

Tu génères des données pour entraîner un correcteur automatique. Pour CHAQUE fiche ci-dessous, rédige la réponse
qu'un lycéen a écrite sur sa copie, en respectant EXACTEMENT la fiche, puis les justifications de correction.

## Règles absolues
1. Critère [VALIDÉ] : l'élément attendu est clairement présent ; un correcteur accorde les points sans hésiter.
2. Critère [RATÉ] : l'élément correct n'apparaît NULLE PART (ni barré, ni corrigé ensuite, ni sous une autre forme,
   ni comme résultat « tombé juste »). L'élève commet l'erreur indiquée naturellement, il croit avoir raison.
3. Cohérence : un résultat qui découle d'une erreur porte cette erreur (report d'erreur). Vérifie tes calculs : si
   l'élève utilise une valeur fausse, le nombre obtenu doit être celui que donne vraiment ce calcul faux.
4. Si la fiche est impossible à respecter telle quelle (ex. formule RATÉE mais résultat qui en découle VALIDÉ),
   rate le critère par OMISSION (étape ou justification absente) au lieu de l'erreur suggérée, et explique-le en
   une phrase dans le champ "ajustement". Sinon "ajustement" vaut null. La liste VALIDÉ/RATÉ est prioritaire.
5. Écriture manuscrite retranscrite : PAS de LaTeX, pas de $, pas de \frac, pas de Markdown (**gras**, titres).
   Formules en texte simple (v = d/t, 3,0×10^8 m/s, √(2gH), Δt), virgule décimale française.
   Passages barrés notés ~~ainsi~~ (rarement ; jamais la bonne réponse d'un critère RATÉ).
6. Respecte le profil (niveau de langue, abréviations « dc », « cad », fautes d'orthographe…) et la longueur.
   Varie les tournures d'une copie à l'autre : pas de formule d'ouverture répétée (« On sait que… » partout).
6 bis. Ne recopie JAMAIS mot pour mot le texte des critères ou du corrigé (ni « Conversion des tonnes en g : »,
   ni les parenthèses de la grille) : l'élève exprime l'idée avec SES mots et sa démarche, comme sur une vraie copie.
7. Aucun commentaire méta dans la copie (pas de « erreur volontaire », pas de mention des critères ou de la fiche).
8. Justifications : une phrase courte par critère, qui cite ou résume ce que la copie contient réellement
   (élément présent pour un VALIDÉ, erreur ou manque précis pour un RATÉ). Commentaire : 1-2 phrases à l'élève.

## Sortie
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_017.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
{"spec_id": "...", "copie": "...", "justifications": {"C1": "...", "C2": "..."}, "commentaire": "...", "ajustement": null}
Toutes les fiches du lot doivent y être (50 objets), avec une justification pour CHAQUE critère.
Si le fichier est long, tu peux l'écrire en plusieurs fois (Write puis Edit pour ajouter la suite), mais le
résultat final doit être une seule liste JSON valide. Ne réponds rien d'autre qu'un bref compte rendu à la fin
(nombre de copies écrites, nombre d'ajustements).

## Exemple de copie bien réalisée (autre sujet)
Fiche : C1 RATÉ (oublie le facteur 2 de la stœchiométrie), C2 VALIDÉ, C3 RATÉ (mauvaise masse molaire) — profil en difficulté.
Copie :
on a CA = 3,5x10^-2 mol/L
dc AT = CA x M = 3,5x10^-2 x 150 = 5,25 g/L
l'acidité totale du vin est de 5,3 g/L

---
## Exercice : Coloration de la laine
Contexte et données : Synthèse d'un colorant à partir d'acide sulfanilique (M = 173,2 g/mol) et de β-naphtol (M = 144,2 g/mol), avec l'acide nitreux HNO2 en excès ; colorant M = 328,3 g/mol ; stœchiométrie 1 : 1 : 1 entre acide sulfanilique, β-naphtol et colorant. Étape 1 du mécanisme : l'ion nitrite NO2− (oxygène porteur d'une charge négative et de doublets non liants) réagit avec H+. Masses introduites : 0,87 g d'acide sulfanilique et 0,72 g de β-naphtol ; masse obtenue 1,53 g. Spectre d'absorption du colorant : maximum vers 480 nm (bleu) ; sur le cercle chromatique, la couleur complémentaire du bleu est l'orange. Vinaigre à 8° : C0 attendue = 1,360 mol/L ; VA = 10,0 mL de vinaigre dilué 10 fois titrés par la soude CB = 0,10 mol/L (bleu de thymol) ; CH3COOH + HO− → CH3COO− + H2O. Douze titrages : VE1 = 13,50 mL ; les concentrations C vont de 1,350 à 1,375 mol/L. Propositions : moyenne 1,9155 / 1,3750 / 1,3621 ; écart-type 0,009 / 0,237 / 1,370. u(Cmoy) = σ/√n ; compatibilité : |x − xref|/u(x).

### Fiche `coloration-de-la-laine__Q1__004`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formé puis consommé au cours du mécanisme.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `coloration-de-la-laine__Q1__005`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formé puis consommé au cours du mécanisme.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `coloration-de-la-laine__Q1__006`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formé puis consommé au cours du mécanisme.
    → à la place, l'élève commet cette erreur : Confond avec un catalyseur (consommé puis régénéré).

### Fiche `coloration-de-la-laine__Q1__007`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formé puis consommé au cours du mécanisme.

### Fiche `coloration-de-la-laine__Q1__008`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formé puis consommé au cours du mécanisme.
    → à la place, l'élève commet cette erreur : Confond avec un catalyseur (consommé puis régénéré).

### Fiche `coloration-de-la-laine__Q1__009`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formé puis consommé au cours du mécanisme.

### Fiche `coloration-de-la-laine__Q1__010`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formé puis consommé au cours du mécanisme.

### Fiche `coloration-de-la-laine__Q1__011`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formé puis consommé au cours du mécanisme.

### Fiche `coloration-de-la-laine__Q1__012`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formé puis consommé au cours du mécanisme.
    → à la place, l'élève commet cette erreur : Confond avec un catalyseur (consommé puis régénéré).

### Fiche `coloration-de-la-laine__Q1__013`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formé puis consommé au cours du mécanisme.

### Fiche `coloration-de-la-laine__Q1__014`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formé puis consommé au cours du mécanisme.
    → à la place, l'élève commet cette erreur : Confond avec un catalyseur (consommé puis régénéré).

### Fiche `coloration-de-la-laine__Q1__015`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formé puis consommé au cours du mécanisme.

### Fiche `coloration-de-la-laine__Q1__016`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formé puis consommé au cours du mécanisme.

### Fiche `coloration-de-la-laine__Q1__017`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formé puis consommé au cours du mécanisme.

### Fiche `coloration-de-la-laine__Q3__002`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O− (riche en électrons).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune).

### Fiche `coloration-de-la-laine__Q3__003`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune).

### Fiche `coloration-de-la-laine__Q3__004`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O− (riche en électrons).
    → à la place, l'élève commet cette erreur : Désigne l'azote comme site donneur sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune).
    → à la place, l'élève commet cette erreur : Inverse donneur et accepteur.

### Fiche `coloration-de-la-laine__Q3__005`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `coloration-de-la-laine__Q3__006`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O− (riche en électrons).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune).

### Fiche `coloration-de-la-laine__Q3__007`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O− (riche en électrons).
    → à la place, l'élève commet cette erreur : Désigne l'azote comme site donneur sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune).
    → à la place, l'élève commet cette erreur : Inverse donneur et accepteur.

### Fiche `coloration-de-la-laine__Q3__008`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune).

### Fiche `coloration-de-la-laine__Q3__009`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune).

### Fiche `coloration-de-la-laine__Q3__010`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune).

### Fiche `coloration-de-la-laine__Q3__011`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune).
    → à la place, l'élève commet cette erreur : Inverse donneur et accepteur.

### Fiche `coloration-de-la-laine__Q3__012`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O− (riche en électrons).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune).

### Fiche `coloration-de-la-laine__Q3__013`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O− (riche en électrons).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune).
    → à la place, l'élève commet cette erreur : Inverse donneur et accepteur.

### Fiche `coloration-de-la-laine__Q3__014`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune).

### Fiche `coloration-de-la-laine__Q3__015`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune).
    → à la place, l'élève commet cette erreur : Inverse donneur et accepteur.

### Fiche `coloration-de-la-laine__Q3__016`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `coloration-de-la-laine__Q3__017`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune).

### Fiche `coloration-de-la-laine__Q5__002`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quantités initiales ≈ 5,0×10^−3 mol chacune.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactif limitant ou proportions stœchiométriques.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__003`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactif limitant ou proportions stœchiométriques.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mmax ≈ 1,6 g.
    → à la place, l'élève commet cette erreur : Additionne les masses des réactifs (1,59 g) sans raisonnement molaire.

### Fiche `coloration-de-la-laine__Q5__004`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactif limitant ou proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Prend HNO2 comme réactif limitant.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__005`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactif limitant ou proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Prend HNO2 comme réactif limitant.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mmax ≈ 1,6 g.
    → à la place, l'élève commet cette erreur : Additionne les masses des réactifs (1,59 g) sans raisonnement molaire.

### Fiche `coloration-de-la-laine__Q5__006`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactif limitant ou proportions stœchiométriques.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__007`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactif limitant ou proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Prend HNO2 comme réactif limitant.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mmax ≈ 1,6 g.
    → à la place, l'élève commet cette erreur : Additionne les masses des réactifs (1,59 g) sans raisonnement molaire.

### Fiche `coloration-de-la-laine__Q5__008`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactif limitant ou proportions stœchiométriques.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__009`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactif limitant ou proportions stœchiométriques.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__010`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quantités initiales ≈ 5,0×10^−3 mol chacune.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactif limitant ou proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__011`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quantités initiales ≈ 5,0×10^−3 mol chacune.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactif limitant ou proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Prend HNO2 comme réactif limitant.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__012`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactif limitant ou proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Prend HNO2 comme réactif limitant.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mmax ≈ 1,6 g.
    → à la place, l'élève commet cette erreur : Additionne les masses des réactifs (1,59 g) sans raisonnement molaire.

### Fiche `coloration-de-la-laine__Q5__013`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quantités initiales ≈ 5,0×10^−3 mol chacune.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactif limitant ou proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mmax ≈ 1,6 g.
    → à la place, l'élève commet cette erreur : Additionne les masses des réactifs (1,59 g) sans raisonnement molaire.

### Fiche `coloration-de-la-laine__Q5__014`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactif limitant ou proportions stœchiométriques.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__015`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quantités initiales ≈ 5,0×10^−3 mol chacune.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactif limitant ou proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mmax ≈ 1,6 g.
    → à la place, l'élève commet cette erreur : Additionne les masses des réactifs (1,59 g) sans raisonnement molaire.

### Fiche `coloration-de-la-laine__Q5__016`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactif limitant ou proportions stœchiométriques.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__017`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactif limitant ou proportions stœchiométriques.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q6__002`
Question Q6 (0,5 pt) : Déterminer le rendement de la synthèse.
Corrigé (pour toi seulement) : ρ = 1,53/1,64 ≈ 0,93 = 93 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρ = mexp/mmax.
    → à la place, l'élève commet cette erreur : Rapport inversé (107 %).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 93 %.

### Fiche `coloration-de-la-laine__Q6__003`
Question Q6 (0,5 pt) : Déterminer le rendement de la synthèse.
Corrigé (pour toi seulement) : ρ = 1,53/1,64 ≈ 0,93 = 93 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρ = mexp/mmax.
    → à la place, l'élève commet cette erreur : Rapport inversé (107 %).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 93 %.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `coloration-de-la-laine__Q6__004`
Question Q6 (0,5 pt) : Déterminer le rendement de la synthèse.
Corrigé (pour toi seulement) : ρ = 1,53/1,64 ≈ 0,93 = 93 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρ = mexp/mmax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 93 %.

### Fiche `coloration-de-la-laine__Q6__005`
Question Q6 (0,5 pt) : Déterminer le rendement de la synthèse.
Corrigé (pour toi seulement) : ρ = 1,53/1,64 ≈ 0,93 = 93 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρ = mexp/mmax.
    → à la place, l'élève commet cette erreur : Rapport inversé (107 %).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 93 %.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
