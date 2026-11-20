# Lot 040 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_040.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Étude d'un vernis à ongles
Contexte et données : Synthèse de l'éthanoate d'éthyle CH3COOC2H5 (acide éthanoïque + éthanol, acide sulfurique, chauffage à reflux). Étape 1 du mécanisme : flèche courbe d'un doublet non liant d'un oxygène vers H+. Protocole : V1 = 11,7 mL d'éthanol, V2 = 14,3 mL d'acide éthanoïque, 5 gouttes d'acide sulfurique, reflux 15 min (étape 1) ; ampoule à décanter avec 50 mL d'eau salée, élimination de la phase aqueuse (étape 2) ; lavage par l'hydrogénocarbonate de sodium, séchage, filtration (étape 3). Données (M en g/mol ; ρ en g/mL ; solubilité dans l'eau salée) : acide éthanoïque 60,0 ; 1,05 ; très grande — éthanol 46,1 ; 0,789 ; très grande — éthanoate d'éthyle 88,1 ; 0,902 ; presque nulle — acide sulfurique 98,0 ; très grande — eau salée ρ = 1,15. Couples CO2,H2O/HCO3− et CH3COOH/CH3COO−. Volume d'ester obtenu : 12,0 mL ; acide éthanoïque en excès. Propositions : A, éthanol en excès ; B, doubler l'acide sulfurique ; C, éliminer l'eau formée. Dosage du pigment Fe2O3 (optimum à 5 % en masse) : solution mère C0 = 3,58×10^−4 mol/L d'ions Fe2+ ; étalons de 50,0 mL avec Vi = 2,0 à 12,0 mL (S5 : 10,0 mL). Spectre d'absorption : maximum vers 510 nm. Courbe d'étalonnage A = f(C) : droite passant par l'origine ; A = 0,360 correspond à C = 32 µmol/L. Échantillon : m = 0,0103 g de vernis dans 50,0 mL ; Fe2O3 + 6H3O+ → 2Fe3+ + 9H2O ; chaque Fe3+ devient un Fe2+ ; As = 0,360 ; M(Fe2O3) = 159,7 g/mol.

### Fiche `etude-d-un-vernis-a-ongles__Q10__002`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par l'absorbance maximale.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q10__003`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
    → à la place, l'élève commet cette erreur : Choisit la longueur d'onde de la couleur perçue (rouge).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par l'absorbance maximale.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q10__004`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__005`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 510 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__006`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
    → à la place, l'élève commet cette erreur : Choisit la longueur d'onde de la couleur perçue (rouge).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__007`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
    → à la place, l'élève commet cette erreur : Choisit la longueur d'onde de la couleur perçue (rouge).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par l'absorbance maximale.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `etude-d-un-vernis-a-ongles__Q10__008`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 510 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__009`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
    → à la place, l'élève commet cette erreur : Choisit la longueur d'onde de la couleur perçue (rouge).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par l'absorbance maximale.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `etude-d-un-vernis-a-ongles__Q10__010`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__011`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 510 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par l'absorbance maximale.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__012`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 510 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__013`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__014`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 510 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par l'absorbance maximale.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__015`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par l'absorbance maximale.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-un-vernis-a-ongles__Q10__016`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 510 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__017`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 510 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par l'absorbance maximale.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `etude-d-un-vernis-a-ongles__Q11__002`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi A = k·C.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite sans mentionner l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__003`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi A = k·C.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__004`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi A = k·C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite sans mentionner l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__005`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi A = k·C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__006`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi A = k·C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__007`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi A = k·C.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__008`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi A = k·C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite sans mentionner l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__009`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi A = k·C.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite sans mentionner l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__010`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi A = k·C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite sans mentionner l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__011`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi A = k·C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__012`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi A = k·C.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__013`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi A = k·C.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite sans mentionner l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__014`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi A = k·C.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__015`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi A = k·C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__016`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi A = k·C.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__017`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi A = k·C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q12__002`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.
    → à la place, l'élève commet cette erreur : Multiplie par 2 au lieu de diviser.

### Fiche `etude-d-un-vernis-a-ongles__Q12__003`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2+) = C·V = 1,6×10^−6 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2O3) = n(Fe3+)/2.

### Fiche `etude-d-un-vernis-a-ongles__Q12__004`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Volume en mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe3+) = n(Fe2+).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.
    → à la place, l'élève commet cette erreur : Multiplie par 2 au lieu de diviser.

### Fiche `etude-d-un-vernis-a-ongles__Q12__005`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2+) = C·V = 1,6×10^−6 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe3+) = n(Fe2+).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2O3) = n(Fe3+)/2.

### Fiche `etude-d-un-vernis-a-ongles__Q12__006`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 32 µmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.

### Fiche `etude-d-un-vernis-a-ongles__Q12__007`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2+) = C·V = 1,6×10^−6 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe3+) = n(Fe2+).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2O3) = n(Fe3+)/2.

### Fiche `etude-d-un-vernis-a-ongles__Q12__008`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 32 µmol/L.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Volume en mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe3+) = n(Fe2+).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.
    → à la place, l'élève commet cette erreur : Multiplie par 2 au lieu de diviser.

### Fiche `etude-d-un-vernis-a-ongles__Q12__009`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2+) = C·V = 1,6×10^−6 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `etude-d-un-vernis-a-ongles__Q12__010`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2+) = C·V = 1,6×10^−6 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `etude-d-un-vernis-a-ongles__Q12__011`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Volume en mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2O3) = n(Fe3+)/2.

### Fiche `etude-d-un-vernis-a-ongles__Q12__012`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.
    → à la place, l'élève commet cette erreur : Multiplie par 2 au lieu de diviser.

### Fiche `etude-d-un-vernis-a-ongles__Q12__013`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Volume en mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe3+) = n(Fe2+).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.
    → à la place, l'élève commet cette erreur : Multiplie par 2 au lieu de diviser.

### Fiche `etude-d-un-vernis-a-ongles__Q12__014`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 32 µmol/L.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Volume en mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.
    → à la place, l'élève commet cette erreur : Multiplie par 2 au lieu de diviser.

### Fiche `etude-d-un-vernis-a-ongles__Q12__015`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Volume en mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe3+) = n(Fe2+).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2O3) = n(Fe3+)/2.

### Fiche `etude-d-un-vernis-a-ongles__Q12__016`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2+) = C·V = 1,6×10^−6 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe3+) = n(Fe2+).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2O3) = n(Fe3+)/2.

### Fiche `etude-d-un-vernis-a-ongles__Q12__017`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 32 µmol/L.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Fe2O3) = n(Fe3+)/2.

### Fiche `etude-d-un-vernis-a-ongles__Q13__002`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pourcentage ≈ 1,2 %.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : < 5 % : non optimal.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `etude-d-un-vernis-a-ongles__Q13__003`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : < 5 % : non optimal.
    → à la place, l'élève commet cette erreur : Conclut optimal.
