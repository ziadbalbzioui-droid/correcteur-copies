# Lot 099 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_099.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le kéfir de fruit
Contexte et données : Titrage conductimétrique de V1 = 250,0 mL d'eau du robinet par le nitrate d'argent C = 1,00×10^−2 mol/L : Ag+ + Cl− → AgCl(s). M(Cl) = 35,5 g/mol ; λ(Cl−) = 7,6 ; λ(NO3−) = 7,1 ; λ(Ag+) = 6,2 mS·m²/mol. Programme Python : ligne 4 « V1 = … » (volume titré en mL), ligne 5 « C = … » (mol/L), ligne 7 « VE = … », lignes 11 et 13 déjà écrites sur le modèle [valeur pour V = 0, V = VE, V = Vmax] ; ligne 15 « nproduit = [ … ] » (AgCl formé), volumes en mL convertis par 0.001. Figure 2 : σ diminue légèrement puis augmente ; les deux droites se coupent à VE = 10,8 mL. Teneur maximale en chlorure pour la fermentation : 2 g/L. Fermentation : C6H12O6 → 2 CH3CH2OH + 2 CO2(g) ; M(glucose) = 180,0 g/mol ; VBoisson = 1 L ; 20 g de glucose introduits ; suivi de la concentration en éthanol. Figure 3 : ln Cglu en fonction de t, droite d'équation ln Cglu = −5,34×10^−6·t − 2,22 ; t1/2 = ln2/k. Recette : fermenter au moins 24 h. IR : O–H 3 200–3 700 cm^−1 (forte, large) ; C=O 1 650–1 730 (forte, fine) ; C=C 1 620–1 680. Spectre B : bande forte et large vers 3 200–3 400 cm^−1 ; spectre A : pas de bande O–H. Seul l'acide citrique possède des liaisons O–H (le citral est un aldéhyde). Solubilités : limonène et citral très peu solubles dans l'eau, convenables dans l'acétate d'éthyle, grandes dans le cyclohexane ; acide citrique grande dans l'eau et dans l'acétate d'éthyle, nulle dans le cyclohexane. Miscibilité avec l'eau : acétate d'éthyle faible, cyclohexane nulle. CCM : l'extrait K donne une seule tache, à la même hauteur que l'acide citrique A.

### Fiche `le-kefir-de-fruit__Q7__008`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 10,8 mL (intersection des droites).
    → à la place, l'élève commet cette erreur : Lit le minimum de σ de façon imprécise (ou 15 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−2 g/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.
    → à la place, l'élève commet cette erreur : Pas de conclusion.

### Fiche `le-kefir-de-fruit__Q7__009`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__010`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__011`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm = C·VE·M(Cl)/V1.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__012`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__013`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 10,8 mL (intersection des droites).
    → à la place, l'élève commet cette erreur : Lit le minimum de σ de façon imprécise (ou 15 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm = C·VE·M(Cl)/V1.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__014`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm = C·VE·M(Cl)/V1.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-kefir-de-fruit__Q7__015`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__016`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__017`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−2 g/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.
    → à la place, l'élève commet cette erreur : Pas de conclusion.

### Fiche `le-kefir-de-fruit__Q8__002`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__003`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__004`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__005`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__006`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode pertinente (pression ou volume de CO2, masse…).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `le-kefir-de-fruit__Q8__007`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode pertinente (pression ou volume de CO2, masse…).
    → à la place, l'élève commet cette erreur : Propose une CCM.

### Fiche `le-kefir-de-fruit__Q8__008`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__009`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode pertinente (pression ou volume de CO2, masse…).
    → à la place, l'élève commet cette erreur : Propose une CCM.

### Fiche `le-kefir-de-fruit__Q8__010`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode pertinente (pression ou volume de CO2, masse…).
    → à la place, l'élève commet cette erreur : Propose une CCM.

### Fiche `le-kefir-de-fruit__Q8__011`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__012`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__013`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode pertinente (pression ou volume de CO2, masse…).
    → à la place, l'élève commet cette erreur : Propose une CCM.

### Fiche `le-kefir-de-fruit__Q8__014`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__015`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__016`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q8__017`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q9__002`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Restant = initial − consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-kefir-de-fruit__Q9__003`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
    → à la place, l'élève commet cette erreur : Recopie la relation sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-kefir-de-fruit__Q9__004`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
    → à la place, l'élève commet cette erreur : Recopie la relation sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : néth = Céth·VBoisson.

### Fiche `le-kefir-de-fruit__Q9__005`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.

### Fiche `le-kefir-de-fruit__Q9__006`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
    → à la place, l'élève commet cette erreur : Recopie la relation sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-kefir-de-fruit__Q9__007`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Tableau d'avancement.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Restant = initial − consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie : consommé = néth/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : néth = Céth·VBoisson.

### Fiche `le-kefir-de-fruit__Q9__008`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-kefir-de-fruit__Q9__009`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-kefir-de-fruit__Q9__010`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Restant = initial − consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-kefir-de-fruit__Q9__011`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Restant = initial − consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie : consommé = néth/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : néth = Céth·VBoisson.

### Fiche `le-kefir-de-fruit__Q9__012`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
    → à la place, l'élève commet cette erreur : Recopie la relation sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-kefir-de-fruit__Q9__013`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : néth = Céth·VBoisson.

### Fiche `le-kefir-de-fruit__Q9__014`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.

### Fiche `le-kefir-de-fruit__Q9__015`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Restant = initial − consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie : consommé = néth/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : néth = Céth·VBoisson.

### Fiche `le-kefir-de-fruit__Q9__016`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Restant = initial − consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie : consommé = néth/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-kefir-de-fruit__Q9__017`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Restant = initial − consommé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie : consommé = néth/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : néth = Céth·VBoisson.

---
## Exercice : Le Mölkky
Contexte et données : Bâton de masse m lancé, soumis uniquement à son poids, référentiel terrestre galiléen. Repère : Ox horizontal, Oy vertical vers le haut ; à t = 0, G est en (0 ; h), vitesse initiale v0 faisant l'angle α avec l'horizontale. Données : v0 = 4,9 m/s ; h = 0,70 m ; α = 30° ; g = 9,8 m/s². Le joueur a 41 points et doit atteindre exactement 50 ; quille 9 (9 points) à xq9 = 3,0 m, quille 1 à 4,0 m, quille 5 à 5,0 m ; quilles assimilées à des points au sol ; pas de rebond. Programme Python (figure 3) : ligne 18 Ec = 0.5*0.4*(vx[i]**2 + vy[i]**2) ; ligne 20 Ep = 0.4*9.81*y[i] ; ligne 22 « Em = » à compléter. Figure 4 : courbe A croissante au début du vol puis décroissante, courbe B décroissante au début puis croissante, courbe C constante ; la courbe de Ep s'annule à t ≈ 0,7 s.

### Fiche `le-molkky__Q1__002`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `le-molkky__Q1__003`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
    → à la place, l'élève commet cette erreur : Énonce le principe d'inertie à la place.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = g (poids seul).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `le-molkky__Q1__004`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-molkky__Q1__005`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `le-molkky__Q1__006`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-molkky__Q1__007`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `le-molkky__Q1__008`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = g (poids seul).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `le-molkky__Q1__009`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
