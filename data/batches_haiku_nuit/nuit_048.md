# Lot 048 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_048.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__002`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = n(e−)/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__003`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__004`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
    → à la place, l'élève commet cette erreur : n(H2) = 2·n(e−).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 3,06×10^−5 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__005`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = n(e−)/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__006`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = n(e−)/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__007`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
    → à la place, l'élève commet cette erreur : n(H2) = 2·n(e−).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 3,06×10^−5 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__008`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = n(e−)/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__009`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Prend n(H2) = n(e−) puis M = 1,0 g/mol (résultat juste par compensation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : M(H2) = 2,0 g/mol.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__010`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__011`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Prend n(H2) = n(e−) puis M = 1,0 g/mol (résultat juste par compensation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__012`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = n(e−)/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : M(H2) = 2,0 g/mol.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__013`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 3,06×10^−5 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__014`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Prend n(H2) = n(e−) puis M = 1,0 g/mol (résultat juste par compensation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 3,06×10^−5 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__015`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__016`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = n(e−)/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__017`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : M(H2) = 2,0 g/mol.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__002`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E ≈ 14,0 J au laboratoire.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité avec 400 kg = 4,00×10^5 g.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E400 ≈ 1,8×10^11 J.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__003`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__004`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité avec 400 kg = 4,00×10^5 g.
    → à la place, l'élève commet cette erreur : Oublie de convertir 400 kg en g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E400 ≈ 1,8×10^11 J.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__005`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = U·I·Δt.
    → à la place, l'élève commet cette erreur : E = U·I (oubli de Δt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E ≈ 14,0 J au laboratoire.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E400 ≈ 1,8×10^11 J.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__006`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = U·I·Δt.
    → à la place, l'élève commet cette erreur : E = U·I (oubli de Δt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E400 ≈ 1,8×10^11 J.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__007`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__008`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Passer par n(H2) = 2×10^5 mol, n(e−) = 4×10^5 mol, Q = n·F, E = U·Q.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__009`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = U·I·Δt.
    → à la place, l'élève commet cette erreur : E = U·I (oubli de Δt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E ≈ 14,0 J au laboratoire.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité avec 400 kg = 4,00×10^5 g.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E400 ≈ 1,8×10^11 J.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__010`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__011`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E ≈ 14,0 J au laboratoire.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité avec 400 kg = 4,00×10^5 g.
    → à la place, l'élève commet cette erreur : Oublie de convertir 400 kg en g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E400 ≈ 1,8×10^11 J.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__012`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = U·I·Δt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E ≈ 14,0 J au laboratoire.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité avec 400 kg = 4,00×10^5 g.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E400 ≈ 1,8×10^11 J.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__013`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E ≈ 14,0 J au laboratoire.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__014`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = U·I·Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__015`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité avec 400 kg = 4,00×10^5 g.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__016`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = U·I·Δt.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité avec 400 kg = 4,00×10^5 g.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__017`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__002`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__003`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.
    → à la place, l'élève commet cette erreur : Conclut que c'est cohérent sans comparer.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__004`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 29,7 MWh et commentaire.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__005`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 29,7 MWh et commentaire.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__006`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion en MWh (≈ 51 MWh).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.
    → à la place, l'élève commet cette erreur : Conclut que c'est cohérent sans comparer.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__007`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.
    → à la place, l'élève commet cette erreur : Conclut que c'est cohérent sans comparer.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__008`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.
    → à la place, l'élève commet cette erreur : Conclut que c'est cohérent sans comparer.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__009`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__010`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.
    → à la place, l'élève commet cette erreur : Conclut que c'est cohérent sans comparer.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__011`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__012`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 29,7 MWh et commentaire.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__013`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 29,7 MWh et commentaire.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__014`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion en MWh (≈ 51 MWh).
    → à la place, l'élève commet cette erreur : Multiplie par 3 600 au lieu de diviser.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.
    → à la place, l'élève commet cette erreur : Conclut que c'est cohérent sans comparer.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__015`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion en MWh (≈ 51 MWh).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 29,7 MWh et commentaire.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__016`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 29,7 MWh et commentaire.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__017`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 29,7 MWh et commentaire.
    → à la place, l'élève commet cette erreur : Conclut que c'est cohérent sans comparer.

---
## Exercice : Installation d'un panneau routier
Contexte et données : Panneau lumineux alimenté par un panneau solaire (silicium, gap Egap = 1,12 eV entre bande de valence et bande de conduction) avec batterie et radar. Données : h = 6,63×10^−34 J·s ; 1 eV = 1,60×10^−19 J ; c = 3,00×10^8 m/s ; Ps = 1 000 W/m² ; vlim = 30 km/h ; vitesse seuil d'allumage 25 km/h ; fE = 24,125 GHz ; |Δf| = 2·fE·v/c. Figure 2 : le spectre solaire au sol s'étend d'environ 300 à 2 500 nm, l'essentiel de la puissance se situe entre 400 et 1 100 nm. Panneau : Umax = 23,76 V ; Imax = 0,89 A ; rendement annoncé 12 % ; dimensions 795 × 220 mm. Véhicule qui s'approche : |Δf| = 2 010 Hz. Batterie de 4 000 mAh ; Imoyenne = 0,79 A.

### Fiche `installation-d-un-panneau-routier__Q10__002`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent.

### Fiche `installation-d-un-panneau-routier__Q10__003`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent.
