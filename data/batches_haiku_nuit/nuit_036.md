# Lot 036 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_036.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Eau de Quinton
Contexte et données : Conductivités molaires ioniques (S·m²/mol) : Cl− 7,63×10^−3 ; Ag+ 6,19×10^−3 ; NO3− 7,14×10^−3 ; Na+ 5,01×10^−3. M(Cl) = 35,5 g/mol ; eau de mer bretonne : 19,4 g/L d'ions chlorure ; sang : 100 à 110 mmol/L ; isotonique si [Cl−] est dans cet intervalle. Eau de Quinton isotonique = eau commerciale (hypertonique, assimilée à l'eau de mer) diluée 5 fois. Titrage : V1 = 10,0 mL d'eau hypertonique + 200 mL d'eau, titrés par le nitrate d'argent C2 = 3,00×10^−1 mol/L ; précipité AgCl. Simulation Python (figure 2) : A diminue puis devient nulle après l'équivalence ; B nulle jusqu'à l'équivalence puis croît ; C croît en permanence ; D constante. Ligne 15 : V_E = … Figure A1 : la conductivité diminue puis augmente, équivalence à VE = 18,0 mL. u(C) = C·√((u(V1)/V1)² + (u(VE)/VE)² + (u(C2)/C2)²), avec u(VE) = 0,5 mL, u(V1) = 0,02 mL, u(C2) = 2×10^−3 mol/L.

### Fiche `eau-de-quinton__Q4__010`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = NO3− et D = Na+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse C et D.

### Fiche `eau-de-quinton__Q4__011`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q4__012`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q4__013`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q4__014`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = NO3− et D = Na+ justifiés.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `eau-de-quinton__Q4__015`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Cl− et B = Ag+ justifiés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q4__016`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = NO3− et D = Na+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse C et D.

### Fiche `eau-de-quinton__Q4__017`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Cl− et B = Ag+ justifiés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q5__002`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_E = C_1*V_1/C_2.

### Fiche `eau-de-quinton__Q5__003`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `eau-de-quinton__Q5__004`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_E = C_1*V_1/C_2.

### Fiche `eau-de-quinton__Q5__005`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `eau-de-quinton__Q5__006`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : V_E = C_2*V_1/C_1.

### Fiche `eau-de-quinton__Q5__007`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_E = C_1*V_1/C_2.

### Fiche `eau-de-quinton__Q5__008`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : V_E = C_2*V_1/C_1.

### Fiche `eau-de-quinton__Q5__009`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_E = C_1*V_1/C_2.

### Fiche `eau-de-quinton__Q5__010`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : V_E = C_2*V_1/C_1.

### Fiche `eau-de-quinton__Q5__011`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : V_E = C_2*V_1/C_1.

### Fiche `eau-de-quinton__Q5__012`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : V_E = C_2*V_1/C_1.

### Fiche `eau-de-quinton__Q5__013`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `eau-de-quinton__Q5__014`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `eau-de-quinton__Q5__015`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_E = C_1*V_1/C_2.

### Fiche `eau-de-quinton__Q5__016`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : V_E = C_2*V_1/C_1.

### Fiche `eau-de-quinton__Q5__017`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : V_E = C_2*V_1/C_1.

### Fiche `eau-de-quinton__Q6__002`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après : ajout d'Ag+ et NO3−, donc σ augmente.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `eau-de-quinton__Q6__003`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car les ions disparaissent tous.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q6__004`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car les ions disparaissent tous.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après : ajout d'Ag+ et NO3−, donc σ augmente.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `eau-de-quinton__Q6__005`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car les ions disparaissent tous.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après : ajout d'Ag+ et NO3−, donc σ augmente.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `eau-de-quinton__Q6__006`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q6__007`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après : ajout d'Ag+ et NO3−, donc σ augmente.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `eau-de-quinton__Q6__008`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q6__009`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car les ions disparaissent tous.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q6__010`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q6__011`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après : ajout d'Ag+ et NO3−, donc σ augmente.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `eau-de-quinton__Q6__012`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q6__013`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q6__014`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q6__015`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q6__016`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car les ions disparaissent tous.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après : ajout d'Ag+ et NO3−, donc σ augmente.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `eau-de-quinton__Q6__017`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après : ajout d'Ag+ et NO3−, donc σ augmente.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `eau-de-quinton__Q7__002`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Utilise V1 = 210 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__003`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Utilise V1 = 210 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__004`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = 18,0 mL (intersection des deux droites).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__005`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 19,2 g/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `eau-de-quinton__Q7__006`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Utilise V1 = 210 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 19,2 g/L.
    → à la place, l'élève commet cette erreur : Divise par M au lieu de multiplier.

### Fiche `eau-de-quinton__Q7__007`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = 18,0 mL (intersection des deux droites).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 19,2 g/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `eau-de-quinton__Q7__008`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__009`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = 18,0 mL (intersection des deux droites).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 19,2 g/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `eau-de-quinton__Q7__010`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__011`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.
