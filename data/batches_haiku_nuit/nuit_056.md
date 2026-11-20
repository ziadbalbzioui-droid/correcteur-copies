# Lot 056 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_056.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : L'ammoniac, un futur carburant pour les transports maritimes
Contexte et données : NH3 : Z(N) = 7 ; électronégativités χ(N) = 3,04, χ(H) = 2,20, χ(O) = 3,44 ; molécule pyramidale. pKA(NH4+/NH3) = 9,2. Indicateurs : hélianthine 3,1–4,4 ; rouge de méthyle 4,2–6,2 ; BBT 6,0–7,6 (jaune/bleu) ; thymolphtaléine 9,3–10,5. Expérience du jet d'eau, puis ajout de BBT ; solution d'ammoniac de pH 11,0. Titrage simulé de VB = 20,0 mL par HCl CA = 0,100 mol/L : méthode des tangentes, Véq = 10,0 mL et pHéq ≈ 5,5. Synthèse : 6,0 mol de N2 + 6,0 mol de H2 donnent 0,80 mol de NH3. Projet de Pilbara : 640 t de H2 par an ; rendement de production d'ammoniac de 20 %. Électrodes : 2H+ + 2e− → H2 ; 2H2O → O2 + 4H+ + 4e−. L'électrode A est reliée à la borne négative, l'électrode B à la borne positive ; 4,0 mL de gaz recueillis côté A et 2,0 mL côté B. Vm = 24 L/mol ; NA = 6,02×10^23 ; e = 1,6×10^−19 C ; Q = I·Δt = ne·NA·e ; durée 3 min 20 s ; I = 0,16 A ; M(H) = 1,0 ; M(N) = 14,0 g/mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__002`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : M(H2) = 1,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avec rendement : ≈ 720 t, et commentaire.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__003`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie n(NH3) = 2/3·n(H2).
    → à la place, l'élève commet cette erreur : Utilise n(NH3) = 3/2·n(H2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : M(H2) = 1,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avec rendement : ≈ 720 t, et commentaire.
    → à la place, l'élève commet cette erreur : Divise par 0,20 au lieu de multiplier.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__004`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : M(H2) = 1,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avec rendement : ≈ 720 t, et commentaire.
    → à la place, l'élève commet cette erreur : Divise par 0,20 au lieu de multiplier.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__005`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse théorique ≈ 3,6×10^3 t.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__006`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie n(NH3) = 2/3·n(H2).
    → à la place, l'élève commet cette erreur : Utilise n(NH3) = 3/2·n(H2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : M(H2) = 1,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__007`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : M(H2) = 1,0 g/mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avec rendement : ≈ 720 t, et commentaire.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__008`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse théorique ≈ 3,6×10^3 t.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__009`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie n(NH3) = 2/3·n(H2).
    → à la place, l'élève commet cette erreur : Utilise n(NH3) = 3/2·n(H2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__010`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse théorique ≈ 3,6×10^3 t.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__011`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse théorique ≈ 3,6×10^3 t.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__012`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie n(NH3) = 2/3·n(H2).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : M(H2) = 1,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__013`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie n(NH3) = 2/3·n(H2).
    → à la place, l'élève commet cette erreur : Utilise n(NH3) = 3/2·n(H2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse théorique ≈ 3,6×10^3 t.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__014`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie n(NH3) = 2/3·n(H2).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : M(H2) = 1,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__015`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : M(H2) = 1,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__016`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie n(NH3) = 2/3·n(H2).
    → à la place, l'élève commet cette erreur : Utilise n(NH3) = 3/2·n(H2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse théorique ≈ 3,6×10^3 t.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avec rendement : ≈ 720 t, et commentaire.
    → à la place, l'élève commet cette erreur : Divise par 0,20 au lieu de multiplier.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__017`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie n(NH3) = 2/3·n(H2).
    → à la place, l'élève commet cette erreur : Utilise n(NH3) = 3/2·n(H2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse théorique ≈ 3,6×10^3 t.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avec rendement : ≈ 720 t, et commentaire.
    → à la place, l'élève commet cette erreur : Divise par 0,20 au lieu de multiplier.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__002`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Argumente avec la masse molaire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).
    → à la place, l'élève commet cette erreur : Conclut que NH3 est apolaire car symétrique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__003`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Liaisons N–H polarisées (différence d'électronégativité 0,84).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__004`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).
    → à la place, l'élève commet cette erreur : Conclut que NH3 est apolaire car symétrique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__005`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Liaisons N–H polarisées (différence d'électronégativité 0,84).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__006`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Liaisons N–H polarisées (différence d'électronégativité 0,84).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).
    → à la place, l'élève commet cette erreur : Conclut que NH3 est apolaire car symétrique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__007`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Liaisons N–H polarisées (différence d'électronégativité 0,84).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).
    → à la place, l'élève commet cette erreur : Conclut que NH3 est apolaire car symétrique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__008`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Argumente avec la masse molaire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).
    → à la place, l'élève commet cette erreur : Conclut que NH3 est apolaire car symétrique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__009`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).
    → à la place, l'élève commet cette erreur : Conclut que NH3 est apolaire car symétrique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__010`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Argumente avec la masse molaire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).
    → à la place, l'élève commet cette erreur : Conclut que NH3 est apolaire car symétrique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__011`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Argumente avec la masse molaire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).
    → à la place, l'élève commet cette erreur : Conclut que NH3 est apolaire car symétrique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__012`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Liaisons N–H polarisées (différence d'électronégativité 0,84).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__013`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Liaisons N–H polarisées (différence d'électronégativité 0,84).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__014`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Liaisons N–H polarisées (différence d'électronégativité 0,84).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).
    → à la place, l'élève commet cette erreur : Conclut que NH3 est apolaire car symétrique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__015`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Argumente avec la masse molaire.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__016`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__017`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Liaisons N–H polarisées (différence d'électronégativité 0,84).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__002`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__003`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__004`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__005`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__006`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.
    → à la place, l'élève commet cette erreur : Cède un proton.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__007`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__008`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__009`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__010`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__011`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__012`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__013`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.
    → à la place, l'élève commet cette erreur : Cède un proton.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__014`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__015`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.
    → à la place, l'élève commet cette erreur : Cède un proton.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__016`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__017`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q4__002`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction de l'ammoniac avec l'eau.
Corrigé (pour toi seulement) : NH3 + H2O ⇄ NH4+ + HO−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NH3 + H2O ⇄ NH4+ + HO−.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q4__003`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction de l'ammoniac avec l'eau.
Corrigé (pour toi seulement) : NH3 + H2O ⇄ NH4+ + HO−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : NH3 + H2O ⇄ NH4+ + HO−.
