# Lot 04 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_04.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `eau-de-quinton__Q4__001`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Cl− et B = Ag+ justifiés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q5__000`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_E = C_1*V_1/C_2.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `eau-de-quinton__Q5__001`
Question Q5 (0,25 pt) : Donner l'expression de la ligne 15 du programme (V_E en fonction de C_1, C_2 et V_1).
Corrigé (pour toi seulement) : V_E = C_1*V_1/C_2
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_E = C_1*V_1/C_2.

### Fiche `eau-de-quinton__Q6__001`
Question Q6 (0,5 pt) : Expliquer l'évolution de la conductivité au cours du dosage.
Corrigé (pour toi seulement) : Loi de Kohlrausch. Avant l'équivalence, les ions Cl− sont remplacés par des NO3− de conductivité molaire plus faible : σ diminue. Après l'équivalence, Ag+ et NO3− s'accumulent : σ augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avant : Cl− remplacés par NO3−, λ(NO3−) < λ(Cl−), donc σ diminue.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après : ajout d'Ag+ et NO3−, donc σ augmente.

### Fiche `eau-de-quinton__Q7__000`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__001`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = 18,0 mL (intersection des deux droites).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Utilise V1 = 210 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 19,2 g/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `eau-de-quinton__Q8__000`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 19,2 ≠ 19,4.

### Fiche `eau-de-quinton__Q8__001`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(CQuinton) ≈ 0,6 g/L.
    → à la place, l'élève commet cette erreur : Mélange mL et L dans les rapports.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,3.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord.

---
## Exercice : Étude d'un herbicide
Contexte et données : Acide pélargonique = acide nonanoïque C8H17COOH (9 carbones, groupe carboxyle). Concentration en masse indiquée par le fabricant : 43,06 g/L ; M = 158 g/mol ; u(cm) = 1,2 g/L ; compatibilité si |x − xref|/u(x) ≤ 2. Matériel : fioles jaugées de 50,0 / 100,0 / 200,0 mL ; pipettes jaugées de 2,0 / 5,0 / 10,0 / 20,0 mL ; éprouvettes ; soude C = 1,00×10^−2 mol/L. Solution S = herbicide dilué 10 fois ; VS = 5,0 mL titrés. Courbe pH-métrique : la méthode des tangentes (ou le maximum de la dérivée) donne VE = 14,4 mL et pH à l'équivalence ≈ 8,6. Indicateurs : hélianthine 3,2–4,4 (rouge/jaune) ; BBT 6,0–7,6 (jaune/bleu) ; indicateur TA 8,2–9,8 (incolore/rose).

### Fiche `etude-d-un-herbicide__Q1__000`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9 carbones : préfixe non.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.
    → à la place, l'élève commet cette erreur : Associe le suffixe à un alcool.

### Fiche `etude-d-un-herbicide__Q1__001`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9 carbones : préfixe non.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.
    → à la place, l'élève commet cette erreur : Associe le suffixe à un alcool.

### Fiche `etude-d-un-herbicide__Q2__000`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 : Vfiole = 10·Vpipette.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `etude-d-un-herbicide__Q2__001`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `etude-d-un-herbicide__Q3__000`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__001`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « pH = 7 ».

### Fiche `etude-d-un-herbicide__Q4__000`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Aucune démarche.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__001`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 14,4 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `etude-d-un-herbicide__Q5__000`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Inverse VS et VE.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CapS ≈ 2,9×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `etude-d-un-herbicide__Q5__001`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.

### Fiche `etude-d-un-herbicide__Q6__000`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__001`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2 ≤ 2 : cohérent.
    → à la place, l'élève commet cette erreur : Conclut sans calculer z.

### Fiche `etude-d-un-herbicide__Q7__000`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHE ≈ 8,6.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).

### Fiche `etude-d-un-herbicide__Q7__001`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHE ≈ 8,6.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur TA (zone contenant pHE).

### Fiche `etude-d-un-herbicide__Q8__000`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__001`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

---
## Exercice : Étude d'un vernis à ongles
Contexte et données : Synthèse de l'éthanoate d'éthyle CH3COOC2H5 (acide éthanoïque + éthanol, acide sulfurique, chauffage à reflux). Étape 1 du mécanisme : flèche courbe d'un doublet non liant d'un oxygène vers H+. Protocole : V1 = 11,7 mL d'éthanol, V2 = 14,3 mL d'acide éthanoïque, 5 gouttes d'acide sulfurique, reflux 15 min (étape 1) ; ampoule à décanter avec 50 mL d'eau salée, élimination de la phase aqueuse (étape 2) ; lavage par l'hydrogénocarbonate de sodium, séchage, filtration (étape 3). Données (M en g/mol ; ρ en g/mL ; solubilité dans l'eau salée) : acide éthanoïque 60,0 ; 1,05 ; très grande — éthanol 46,1 ; 0,789 ; très grande — éthanoate d'éthyle 88,1 ; 0,902 ; presque nulle — acide sulfurique 98,0 ; très grande — eau salée ρ = 1,15. Couples CO2,H2O/HCO3− et CH3COOH/CH3COO−. Volume d'ester obtenu : 12,0 mL ; acide éthanoïque en excès. Propositions : A, éthanol en excès ; B, doubler l'acide sulfurique ; C, éliminer l'eau formée. Dosage du pigment Fe2O3 (optimum à 5 % en masse) : solution mère C0 = 3,58×10^−4 mol/L d'ions Fe2+ ; étalons de 50,0 mL avec Vi = 2,0 à 12,0 mL (S5 : 10,0 mL). Spectre d'absorption : maximum vers 510 nm. Courbe d'étalonnage A = f(C) : droite passant par l'origine ; A = 0,360 correspond à C = 32 µmol/L. Échantillon : m = 0,0103 g de vernis dans 50,0 mL ; Fe2O3 + 6H3O+ → 2Fe3+ + 9H2O ; chaque Fe3+ devient un Fe2+ ; As = 0,360 ; M(Fe2O3) = 159,7 g/mol.

### Fiche `etude-d-un-vernis-a-ongles__Q10__000`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 510 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q10__001`
Question Q10 (0,5 pt) : Indiquer, en justifiant, la longueur d'onde de réglage du spectrophotomètre.
Corrigé (pour toi seulement) : λmax ≈ 510 nm, là où l'absorbance est maximale (meilleure précision).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 510 nm.
    → à la place, l'élève commet cette erreur : Choisit la longueur d'onde de la couleur perçue (rouge).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par l'absorbance maximale.

### Fiche `etude-d-un-vernis-a-ongles__Q11__000`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi A = k·C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q11__001`
Question Q11 (0,5 pt) : Justifier que la courbe d'étalonnage vérifie la loi de Beer-Lambert.
Corrigé (pour toi seulement) : Points alignés sur une droite passant par l'origine : A proportionnelle à C (A = k·C).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi A = k·C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `etude-d-un-vernis-a-ongles__Q12__000`
Question Q12 (1 pt) : Montrer que la quantité de Fe2O3 dans l'échantillon vaut 0,80×10^−6 mol.
Corrigé (pour toi seulement) : A = 0,360 ↔ C(Fe2+) = 32 µmol/L ; n(Fe2+) = 32×10^−6×50,0×10^−3 = 1,6×10^−6 mol = n(Fe3+) ; n(Fe2O3) = n(Fe3+)/2 = 0,80×10^−6 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 32 µmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2+) = C·V = 1,6×10^−6 mol.
    → à la place, l'élève commet cette erreur : Volume en mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe3+) = n(Fe2+).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Fe2O3) = n(Fe3+)/2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `etude-d-un-vernis-a-ongles__Q13__000`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__001`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pourcentage ≈ 1,2 %.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par 100.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q1__000`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formule semi-développée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__001`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q2__000`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__001`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q3__000`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absent de l'équation-bilan.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `etude-d-un-vernis-a-ongles__Q4__000`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q5__000`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__001`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique (ester) en haut.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q6__000`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation acido-basique correcte.
    → à la place, l'élève commet cette erreur : Fait réagir HCO3− comme un acide.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dioxyde de carbone.
    → à la place, l'élève commet cette erreur : Dihydrogène.

### Fiche `etude-d-un-vernis-a-ongles__Q6__001`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation acido-basique correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q7__000`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
    → à la place, l'élève commet cette erreur : Utilise le volume comme une quantité de matière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nexp ≈ 0,123 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Prend l'acide éthanoïque comme limitant.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Rapport inversé.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__001`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nexp ≈ 0,123 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Prend l'acide éthanoïque comme limitant.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nmax ≈ 0,200 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Rapport inversé.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 61 %.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `etude-d-un-vernis-a-ongles__Q8__000`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B rejetée (catalyseur sans effet sur le rendement).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C discutée (élimination d'un produit, montage nécessaire).

### Fiche `etude-d-un-vernis-a-ongles__Q8__001`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B rejetée (catalyseur sans effet sur le rendement).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-un-vernis-a-ongles__Q9__000`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__001`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C5 = C0·V0/V5.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,16×10^−5 mol/L.

---
## Exercice : Étude d'une lessive multi-usages
Contexte et données : Lessive au carbonate de sodium (annoncé entre 30 et 60 % en masse). M(Na2CO3) = 106,0 g/mol ; pKA1(CO2,aq/HCO3−) = 6,4 ; pKA2(HCO3−/CO3^2−) = 10,3. Figure 1 (diagramme de distribution) : courbe 1 majoritaire à pH faible, courbe 2 au milieu, courbe 3 à pH élevé ; les courbes 2 et 3 se croisent à 50 % pour pH = 10,3. Protocole : 4,0 g de lessive dissous dans une fiole de 100,0 mL, solution diluée 10 fois, 50,0 mL titrés par HCl à cA = 1,0×10^−1 mol/L. Figure 2 : première équivalence à Véq1 = 7,5 mL (extremum de la dérivée), seconde à Véq2 = 16,9 mL. Pour du carbonate de sodium pur, Véq2 = 2·Véq1.

### Fiche `etude-d-une-lessive-multi-usages__Q1__000`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__001`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 6,4 et 10,3 avec l'ordre correct.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `etude-d-une-lessive-multi-usages__Q2__000`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbes 1 et 3 attribuées avec justification par le pH.
    → à la place, l'élève commet cette erreur : Inverse les courbes 1 et 3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = HCO3−.
    → à la place, l'élève commet cette erreur : Associe sans justifier.
