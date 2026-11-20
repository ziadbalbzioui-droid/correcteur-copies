# Lot 06 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_06.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__000`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__001`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__000`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__001`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xmax = 2,0 mol (H2 limitant).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf < xmax : non totale.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__000`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A : H2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__001`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__000`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Équation non simplifiée (H+ et e− restants).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des volumes 2:1 conforme.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__001`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__000`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 32 C (Δt = 200 s).
    → à la place, l'élève commet cette erreur : Δt = 3,20 min.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__001`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 32 C (Δt = 200 s).
    → à la place, l'élève commet cette erreur : Δt = 3,20 min.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__000`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = ne/2.
    → à la place, l'élève commet cette erreur : n(H2) = ne (8,0 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__001`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = ne/2.
    → à la place, l'élève commet cette erreur : n(H2) = ne (8,0 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__000`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse théorique ≈ 3,6×10^3 t.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avec rendement : ≈ 720 t, et commentaire.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q17__001`
Question Q17 (0,75 pt) : Déterminer la masse d'ammoniac produite en 2024 à partir des 640 t de H2 (rendement 20 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : n(NH3) = 2/3·n(H2) ⇒ m(NH3) = 2/3×(640×10^6/2,0)×17,0 ≈ 3,6×10^9 g = 3,6×10^3 t (théorique) ; avec 20 % : ≈ 7,2×10^2 t, faible devant les 180 millions de tonnes produites par an dans le monde.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie n(NH3) = 2/3·n(H2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse théorique ≈ 3,6×10^3 t.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avec rendement : ≈ 720 t, et commentaire.
    → à la place, l'élève commet cette erreur : Divise par 0,20 au lieu de multiplier.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__000`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Argumente avec la masse molaire.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q2__001`
Question Q2 (0,5 pt) : Donner un argument justifiant la grande solubilité de l'ammoniac dans l'eau.
Corrigé (pour toi seulement) : Liaisons N–H polarisées (Δχ = 0,84) et géométrie pyramidale : NH3 est polaire, comme l'eau (solvant polaire) ; des liaisons hydrogène sont possibles.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Liaisons N–H polarisées (différence d'électronégativité 0,84).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géométrie pyramidale : molécule polaire, comme l'eau (affinité ou liaisons hydrogène).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__000`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton H+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q3__001`
Question Q3 (0,25 pt) : Définir une base selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton H+.
    → à la place, l'élève commet cette erreur : Cède un proton.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q4__000`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction de l'ammoniac avec l'eau.
Corrigé (pour toi seulement) : NH3 + H2O ⇄ NH4+ + HO−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NH3 + H2O ⇄ NH4+ + HO−.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q4__001`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction de l'ammoniac avec l'eau.
Corrigé (pour toi seulement) : NH3 + H2O ⇄ NH4+ + HO−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : NH3 + H2O ⇄ NH4+ + HO−.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q5__000`
Question Q5 (0,5 pt) : En déduire, en justifiant, la couleur de la solution avec le BBT.
Corrigé (pour toi seulement) : Formation d'ions HO− : pH > 7,6, donc le BBT est bleu.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de HO− : solution basique (pH > 7,6).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bleu.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q5__001`
Question Q5 (0,5 pt) : En déduire, en justifiant, la couleur de la solution avec le BBT.
Corrigé (pour toi seulement) : Formation d'ions HO− : pH > 7,6, donc le BBT est bleu.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formation de HO− : solution basique (pH > 7,6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bleu.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q6__000`
Question Q6 (0,5 pt) : Indiquer l'espèce prédominante à pH = 11,0, à l'aide d'un diagramme de prédominance.
Corrigé (pour toi seulement) : pH 11,0 > pKA = 9,2 : NH3 prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diagramme : NH4+ si pH < 9,2, NH3 au-dessus.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NH3.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q6__001`
Question Q6 (0,5 pt) : Indiquer l'espèce prédominante à pH = 11,0, à l'aide d'un diagramme de prédominance.
Corrigé (pour toi seulement) : pH 11,0 > pKA = 9,2 : NH3 prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diagramme : NH4+ si pH < 9,2, NH3 au-dessus.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NH3.
    → à la place, l'élève commet cette erreur : Répond NH4+.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q7__001`
Question Q7 (0,5 pt) : Écrire l'équation support du titrage.
Corrigé (pour toi seulement) : NH3 + H3O+ → NH4+ + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : NH3 + H3O+ → NH4+ + H2O.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q8__001`
Question Q8 (0,5 pt) : Justifier l'utilisation du rouge de méthyle pour ce titrage.
Corrigé (pour toi seulement) : pHéq ≈ 5,5, compris dans la zone de virage du rouge de méthyle (4,2–6,2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq ≈ 5,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Zone de virage contenant pHéq.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q9__000`
Question Q9 (0,75 pt) : Déterminer la concentration CB de la solution d'ammoniac.
Corrigé (pour toi seulement) : Véq = 10,0 mL ; CB·VB = CA·Véq ⇒ CB = 0,100×10,0/20,0 = 5,0×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 10,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Inverse VB et Véq.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5,0×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q9__001`
Question Q9 (0,75 pt) : Déterminer la concentration CB de la solution d'ammoniac.
Corrigé (pour toi seulement) : Véq = 10,0 mL ; CB·VB = CA·Véq ⇒ CB = 0,100×10,0/20,0 = 5,0×10^−2 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 10,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,0×10^−2 mol/L.

---
## Exercice : L'effet photoélectrique et ses applications
Contexte et données : Expérience de Lenard : électrode de zinc éclairée dans un tube à vide. Données : h = 6,63×10^−34 J·s ; Wext(Zn) = 4,3 eV ; me = 9,11×10^−31 kg ; 1 eV = 1,60×10^−19 J ; c = 3,00×10^8 m/s ; E = h·ν = h·c/λ. Partie 2 : panneau photovoltaïque rectangulaire 1 346 mm × 1 112 mm ; Plum = E×S. Lecture sur la figure 2 : puissance électrique maximale Pmax = 140 W pour un éclairement de 800 W/m². Consommation annuelle du particulier : 7 500 kWh, dont la moitié à couvrir ; rendement moyen annuel 10 % ; énergie surfacique reçue 4,1 kWh/m² par jour.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__000`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éjection d'électrons d'un métal sous l'effet de la lumière.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q1__001`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique.
Corrigé (pour toi seulement) : Émission d'électrons par un métal éclairé par une radiation lumineuse ; s'explique par le modèle particulaire : un photon d'énergie suffisante arrache un électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éjection d'électrons d'un métal sous l'effet de la lumière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation photonique : énergie du photon suffisante (≥ travail d'extraction).
    → à la place, l'élève commet cette erreur : Affirme que c'est l'intensité lumineuse qui permet l'éjection.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__000`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité Hz (ou s^−1) et 2 chiffres significatifs.
    → à la place, l'élève commet cette erreur : Donne le résultat en J ou sans unité.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q2__001`
Question Q2 (0,75 pt) : Calculer la fréquence seuil νS permettant une émission photoélectrique pour le zinc.
Corrigé (pour toi seulement) : Wext = h·νS ⇒ νS = Wext/h = 4,3×1,60×10^−19 / 6,63×10^−34 ≈ 1,0×10^15 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : νS = Wext/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J et valeur ≈ 1,0×10^15.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité Hz (ou s^−1) et 2 chiffres significatifs.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__000`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : λS = h·c/Wext directement.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS = c/νS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q3__001`
Question Q3 (0,75 pt) : En déduire la longueur d'onde correspondante et préciser le domaine des ondes électromagnétiques.
Corrigé (pour toi seulement) : λS = c/νS = 3,00×10^8 / 1,04×10^15 ≈ 2,9×10^−7 m (289 nm) < 400 nm : domaine des ultraviolets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS = c/νS.
    → à la place, l'élève commet cette erreur : λ = c·νS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λS ≈ 2,9×10^−7 m (≈ 290 nm) avec unité.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 (2,9×10^−5 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine ultraviolet justifié (λ < 400 nm).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__000`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion explicite : énergie du photon suffisante, effet produit.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q4__001`
Question Q4 (0,5 pt) : On éclaire le zinc avec λ = 250 nm. Justifier que l'effet photoélectrique se produit.
Corrigé (pour toi seulement) : λ = 250 nm < λS ≈ 289 nm donc Ephoton = hc/λ > Wext : le photon a assez d'énergie pour arracher un électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison λ < λS (ou ν > νS, ou Ephoton > Wext).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion explicite : énergie du photon suffisante, effet produit.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q5__000`
Question Q5 (0,75 pt) : Montrer, par un bilan d'énergie, que v = √(2h(ν − νS)/me).
Corrigé (pour toi seulement) : Ephoton = Wext + Ec ⇒ hν = hνS + ½·me·v² ⇒ v² = 2h(ν − νS)/me ⇒ v = √(2h(ν − νS)/me).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan : Ephoton = Wext + Ec (relation d'Einstein).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement : hν = hνS + ½·me·v².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de v.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q5__001`
Question Q5 (0,75 pt) : Montrer, par un bilan d'énergie, que v = √(2h(ν − νS)/me).
Corrigé (pour toi seulement) : Ephoton = Wext + Ec ⇒ hν = hνS + ½·me·v² ⇒ v² = 2h(ν − νS)/me ⇒ v = √(2h(ν − νS)/me).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bilan : Ephoton = Wext + Ec (relation d'Einstein).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement : hν = hνS + ½·me·v².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de v.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q6__000`
Question Q6 (0,5 pt) : Calculer la valeur de cette vitesse.
Corrigé (pour toi seulement) : ν = c/λ = 1,2×10^15 Hz ; v = √(2×6,63×10^−34×(1,2×10^15 − 1,04×10^15)/9,11×10^−31) ≈ 4,9×10^5 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de ν = c/λ puis v ≈ 4,9×10^5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité m/s et chiffres significatifs cohérents.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q6__001`
Question Q6 (0,5 pt) : Calculer la valeur de cette vitesse.
Corrigé (pour toi seulement) : ν = c/λ = 1,2×10^15 Hz ; v = √(2×6,63×10^−34×(1,2×10^15 − 1,04×10^15)/9,11×10^−31) ≈ 4,9×10^5 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calcul de ν = c/λ puis v ≈ 4,9×10^5.
    → à la place, l'élève commet cette erreur : Oublie la racine carrée (≈ 2,4×10^11).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité m/s et chiffres significatifs cohérents.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q7__000`
Question Q7 (0,5 pt) : Identifier le paramètre de la radiation qui influence la vitesse et le sens dans lequel le modifier pour l'augmenter.
Corrigé (pour toi seulement) : Seule la fréquence ν de la radiation varie dans l'expression : il faut augmenter ν (diminuer λ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Paramètre : la fréquence (ou longueur d'onde).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter ν (ou diminuer λ).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q7__001`
Question Q7 (0,5 pt) : Identifier le paramètre de la radiation qui influence la vitesse et le sens dans lequel le modifier pour l'augmenter.
Corrigé (pour toi seulement) : Seule la fréquence ν de la radiation varie dans l'expression : il faut augmenter ν (diminuer λ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Paramètre : la fréquence (ou longueur d'onde).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter ν (ou diminuer λ).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__000`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__001`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Inverse le rapport (η = E·S/P > 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
    → à la place, l'élève commet cette erreur : Garde les dimensions en mm, rendement absurde.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %.
    → à la place, l'élève commet cette erreur : Donne η = 0,117 % (confusion pourcentage).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__000`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
    → à la place, l'élève commet cette erreur : Oublie le facteur 365 (raisonne sur une journée).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__001`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie à produire = 3 750 kWh.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur le réalisme du projet.

---
## Exercice : L'odeur de jasmin
Contexte et données : Synthèse de l'éthanoate de benzyle (C9H10O2, ester) : C2H4O2 + C7H8O ⇄ C9H10O2 + H2O. Données : acide éthanoïque ρ = 1,05 g/mL, M = 60,1 g/mol ; alcool benzylique ρ = 1,04 g/mL, M = 108 g/mol ; ester ρ = 1,05 g/mL, M = 150 g/mol. Protocole : mélange contenant 75 % en volume d'alcool benzylique et 25 % d'acide éthanoïque, avec de l'acide sulfurique (catalyseur) ; 8 tubes de V = 2,0 mL dans un bain thermostaté ; à chaque date, le contenu d'un tube est versé dans de l'eau distillée glacée (étape C), puis l'acide restant est dosé par la soude à 0,20 mol/L. Tableau (t en min → n_ac en mmol) : 2,0 → 6,1 ; 5,5 → 4,1 ; 10,5 → 3,6 ; 15 → 3,3 ; 20 → 3,2 ; 30 → 3,1 ; 40 → 3,0 ; 60 → 2,9. Programme Python : ligne 7 n_0ac = 0.0087 ; ligne 18 à compléter (calcul de n_EB[i]). Courbe en annexe : n_EB tend vers 5,8 mmol ; n_EB = 2,9 mmol vers t ≈ 2 min ; la tangente à l'origine passe par le point M (3 min ; 0,0045 mol). À t = 20 min, v = 6,7×10^−3 mol·L^−1·min^−1. Alcool en excès, rendement de 67 %.

### Fiche `l-odeur-de-jasmin__Q10__000`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `l-odeur-de-jasmin__Q10__001`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination d'un produit (Dean-Stark / distillation).

### Fiche `l-odeur-de-jasmin__Q1__000`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q1__001`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.
