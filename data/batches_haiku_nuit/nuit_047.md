# Lot 047 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_047.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : HOPE, l'espoir du dihydrogène vert
Contexte et données : Production de dihydrogène vert par électrolyse de l'eau de mer, alimentée par une éolienne qui a produit 922 MWh en décembre 2023 (31 jours). Données : M(H) = 1,0 g/mol ; NA = 6,0×10^23 mol^−1 ; e = 1,6×10^−19 C ; F = 96 500 C/mol ; couples H+(aq)/H2(g) et O2(g)/H2O(ℓ) ; 1 Wh = 3 600 J ; Q = I·Δt. Électrolyse au laboratoire : U = 4,74 V ; I = 7,25 mA ; Δt = 6 min 47 s. L'industriel espère produire 400 kg de H2 par jour.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__016`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__017`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__002`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O = O2 + 4H+ + 4e−.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__003`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__004`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__005`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__006`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.
    → à la place, l'élève commet cette erreur : Inverse anode et cathode.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__007`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__008`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__009`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__010`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.
    → à la place, l'élève commet cette erreur : Inverse anode et cathode.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__011`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O = O2 + 4H+ + 4e−.
    → à la place, l'élève commet cette erreur : Demi-équation de l'eau non équilibrée (charges ou H).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__012`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__013`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__014`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.
    → à la place, l'élève commet cette erreur : Inverse anode et cathode.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__015`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.
    → à la place, l'élève commet cette erreur : Inverse anode et cathode.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__016`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__017`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O = O2 + 4H+ + 4e−.
    → à la place, l'élève commet cette erreur : Demi-équation de l'eau non équilibrée (charges ou H).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.
    → à la place, l'élève commet cette erreur : Inverse anode et cathode.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__002`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__003`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__004`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__005`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison des demi-équations avec le même nombre d'électrons.
    → à la place, l'élève commet cette erreur : Additionne sans égaliser les électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Garde des H+ et des électrons dans le bilan.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__006`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Garde des H+ et des électrons dans le bilan.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__007`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__008`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison des demi-équations avec le même nombre d'électrons.
    → à la place, l'élève commet cette erreur : Additionne sans égaliser les électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__009`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison des demi-équations avec le même nombre d'électrons.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__010`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__011`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison des demi-équations avec le même nombre d'électrons.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Garde des H+ et des électrons dans le bilan.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__012`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__013`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Garde des H+ et des électrons dans le bilan.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__014`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__015`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison des demi-équations avec le même nombre d'électrons.
    → à la place, l'élève commet cette erreur : Additionne sans égaliser les électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Garde des H+ et des électrons dans le bilan.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__016`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__017`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison des demi-équations avec le même nombre d'électrons.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Garde des H+ et des électrons dans le bilan.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__002`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = I·Δt/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : Δt = 407 s, I en A.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__003`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__004`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = I·Δt/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__005`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
    → à la place, l'élève commet cette erreur : n = I·Δt·F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__006`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : Δt = 407 s, I en A.
    → à la place, l'élève commet cette erreur : Garde I en mA.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__007`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__008`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__009`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = I·Δt/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__010`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__011`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = I·Δt/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__012`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__013`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
    → à la place, l'élève commet cette erreur : n = I·Δt·F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : Δt = 407 s, I en A.
    → à la place, l'élève commet cette erreur : Prend Δt = 6,47 min.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__014`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
    → à la place, l'élève commet cette erreur : n = I·Δt·F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__015`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = I·Δt/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__016`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = I·Δt/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : Δt = 407 s, I en A.
    → à la place, l'élève commet cette erreur : Prend Δt = 6,47 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__017`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
