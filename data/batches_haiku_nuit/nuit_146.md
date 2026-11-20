# Lot 146 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_146.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Points de règlement au tennis de table
Contexte et données : Balle de 2,7 g, diamètre 40 mm ; g = 9,81 N/kg. Article 2.6.2 : la balle lancée verticalement doit s'élever d'au moins 16 cm. Article 2.1.3 : lâchée de 30 cm, la balle doit rebondir d'environ 23 cm. Balle ponctuelle M, frottements négligés, référentiel terrestre galiléen, axes Ox horizontal et Oy vertical vers le haut. Figure 2 : la chronophotographie du lancer montre un mouvement vertical vers le haut. Figure 3 : v(t) est une droite décroissante passant par A(0 ms ; 3,2 m/s) et B(300 ms ; 0,2 m/s). À t = 0, M est en O avec la vitesse v0. Programme python 1, ligne 6 : v_0 = np.sqrt(2*g*h_max) ; python 2, ligne 8 à compléter : v_ini = … (en km/h). Figure 6 (chute depuis 30 cm puis rebond à t = 0,24 s) : pendant la chute, les ronds (⚫) croissent depuis 0, les triangles (▲) décroissent et les carrés (■) restent constants. Après le rebond : t = 0,27 s : Ec = 5,4 mJ, Epp = 1,3 mJ ; t = 0,29 s : Ec = 4,5 mJ, Epp = 2,2 mJ ; t = 0,32 s : Ec = Epp = 3,4 mJ. Cinémomètre Doppler placé face au joueur : f0 = 24,125 GHz ; |Δf| = 2·f0·v/c ; mesure |Δf| = 4 470 Hz ; record du monde du smash : 112,5 km/h.

### Fiche `points-de-reglement-au-tennis-de-table__Q6__006`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__007`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une origine pertinente (frottements, pointage, lecture).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `points-de-reglement-au-tennis-de-table__Q6__008`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une origine pertinente (frottements, pointage, lecture).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `points-de-reglement-au-tennis-de-table__Q6__009`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une origine pertinente (frottements, pointage, lecture).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `points-de-reglement-au-tennis-de-table__Q6__010`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__011`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__012`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__013`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__014`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__015`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une origine pertinente (frottements, pointage, lecture).
    → à la place, l'élève commet cette erreur : Dit que g change avec la masse de la balle.

### Fiche `points-de-reglement-au-tennis-de-table__Q6__016`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__017`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une origine pertinente (frottements, pointage, lecture).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__002`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dy/dt = v(t).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation correcte (facteur ½).
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__003`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation correcte (facteur ½).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__004`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__005`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation correcte (facteur ½).
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale y(0) = 0.
    → à la place, l'élève commet cette erreur : Pas de constante.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__006`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dy/dt = v(t).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation correcte (facteur ½).
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__007`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dy/dt = v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__008`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dy/dt = v(t).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__009`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__010`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation correcte (facteur ½).
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__011`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__012`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dy/dt = v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__013`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__014`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale y(0) = 0.
    → à la place, l'élève commet cette erreur : Pas de constante.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__015`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation correcte (facteur ½).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__016`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dy/dt = v(t).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation correcte (facteur ½).
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale y(0) = 0.
    → à la place, l'élève commet cette erreur : Pas de constante.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__017`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dy/dt = v(t).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q8__002`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, v = 0 ⇒ tmax = v0/g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Erreur algébrique : hmax = v0²/g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__003`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, v = 0 ⇒ tmax = v0/g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Erreur algébrique : hmax = v0²/g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(2g·hmax).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__004`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Prend y = 0 au sommet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Erreur algébrique : hmax = v0²/g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__005`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__006`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__007`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__008`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, v = 0 ⇒ tmax = v0/g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hmax = v0²/(2g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(2g·hmax).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__009`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, v = 0 ⇒ tmax = v0/g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hmax = v0²/(2g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(2g·hmax).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__010`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Prend y = 0 au sommet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Erreur algébrique : hmax = v0²/g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `points-de-reglement-au-tennis-de-table__Q8__011`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__012`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Prend y = 0 au sommet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Erreur algébrique : hmax = v0²/g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(2g·hmax).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `points-de-reglement-au-tennis-de-table__Q8__013`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, v = 0 ⇒ tmax = v0/g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hmax = v0²/(2g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(2g·hmax).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__014`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__015`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hmax = v0²/(2g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(2g·hmax).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__016`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Prend y = 0 au sommet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Erreur algébrique : hmax = v0²/g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(2g·hmax).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q8__017`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Erreur algébrique : hmax = v0²/g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `points-de-reglement-au-tennis-de-table__Q9__002`
Question Q9 (0,25 pt) : Indiquer la valeur de h_max à saisir pour la condition de l'article 2.6.2.
Corrigé (pour toi seulement) : h_max = 0.16 (m).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0,16 (en m).

### Fiche `points-de-reglement-au-tennis-de-table__Q9__003`
Question Q9 (0,25 pt) : Indiquer la valeur de h_max à saisir pour la condition de l'article 2.6.2.
Corrigé (pour toi seulement) : h_max = 0.16 (m).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0,16 (en m).

### Fiche `points-de-reglement-au-tennis-de-table__Q9__004`
Question Q9 (0,25 pt) : Indiquer la valeur de h_max à saisir pour la condition de l'article 2.6.2.
Corrigé (pour toi seulement) : h_max = 0.16 (m).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0,16 (en m).

### Fiche `points-de-reglement-au-tennis-de-table__Q9__005`
Question Q9 (0,25 pt) : Indiquer la valeur de h_max à saisir pour la condition de l'article 2.6.2.
Corrigé (pour toi seulement) : h_max = 0.16 (m).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0,16 (en m).

### Fiche `points-de-reglement-au-tennis-de-table__Q9__006`
Question Q9 (0,25 pt) : Indiquer la valeur de h_max à saisir pour la condition de l'article 2.6.2.
Corrigé (pour toi seulement) : h_max = 0.16 (m).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 0,16 (en m).
    → à la place, l'élève commet cette erreur : Saisit 16.

### Fiche `points-de-reglement-au-tennis-de-table__Q9__007`
Question Q9 (0,25 pt) : Indiquer la valeur de h_max à saisir pour la condition de l'article 2.6.2.
Corrigé (pour toi seulement) : h_max = 0.16 (m).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0,16 (en m).
