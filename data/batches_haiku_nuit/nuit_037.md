# Lot 037 — rédaction de copies d'élèves (physique-chimie, terminale)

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
6 ter. ANTI-RACCOURCIS (très important : le correcteur entraîné ne doit pas pouvoir deviner la note sur la forme) :
   - Le ton ne dépend PAS de la justesse : un élève qui se trompe est le plus souvent SÛR DE LUI. Les marques de doute
     (« je pense que », « il me semble », « ? ») sont RARES (au plus une copie sur dix) et peuvent aussi apparaître
     dans une copie juste. Ne les utilise jamais comme signal d'erreur.
   - La longueur ne dépend PAS du nombre de critères ratés : une copie fausse peut être longue et détaillée (erreur
     développée avec aplomb), une copie juste peut être très courte.
   - Quand un critère est RATÉ, préfère le plus souvent une erreur écrite et développée plutôt qu'un simple oubli.
   - Pas de formule finale creuse : ni « c'est bon », ni « voilà », ni « c'est ce qu'il fallait démontrer ».
   - Le style d'écriture indiqué dans la fiche peut ne pas correspondre au niveau (un élève soigné peut tout rater,
     un élève brouillon peut tout réussir) : respecte le style ET les critères, indépendamment l'un de l'autre.
7. Aucun commentaire méta dans la copie (pas de « erreur volontaire », pas de mention des critères ou de la fiche).
8. Justifications : une phrase courte par critère, qui cite ou résume ce que la copie contient réellement
   (élément présent pour un VALIDÉ, erreur ou manque précis pour un RATÉ). Commentaire : 1-2 phrases à l'élève.

## Sortie
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_037.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `eau-de-quinton__Q7__012`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__013`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__014`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__015`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = 18,0 mL (intersection des deux droites).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__016`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = 18,0 mL (intersection des deux droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 19,2 g/L.

### Fiche `eau-de-quinton__Q7__017`
Question Q7 (0,75 pt) : Exploiter les résultats pour déterminer la concentration en masse d'ions chlorure CQuinton.
Corrigé (pour toi seulement) : VE = 18,0 mL ; C1 = C2·VE/V1 = 0,300×18,0/10,0 = 0,540 mol/L (les 200 mL d'eau n'interviennent pas) ; Cm = 0,540×35,5 ≈ 19,2 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = 18,0 mL (intersection des deux droites).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 = 0,540 mol/L (sans tenir compte des 200 mL).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 19,2 g/L.
    → à la place, l'élève commet cette erreur : Divise par M au lieu de multiplier.

### Fiche `eau-de-quinton__Q8__002`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(CQuinton) ≈ 0,6 g/L.
    → à la place, l'élève commet cette erreur : Mélange mL et L dans les rapports.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 19,2 ≠ 19,4.

### Fiche `eau-de-quinton__Q8__003`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(CQuinton) ≈ 0,6 g/L.
    → à la place, l'élève commet cette erreur : Mélange mL et L dans les rapports.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord.

### Fiche `eau-de-quinton__Q8__004`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord.

### Fiche `eau-de-quinton__Q8__005`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord.

### Fiche `eau-de-quinton__Q8__006`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(CQuinton) ≈ 0,6 g/L.
    → à la place, l'élève commet cette erreur : Mélange mL et L dans les rapports.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,3.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 19,2 ≠ 19,4.

### Fiche `eau-de-quinton__Q8__007`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(CQuinton) ≈ 0,6 g/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,3.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 19,2 ≠ 19,4.

### Fiche `eau-de-quinton__Q8__008`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,3.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `eau-de-quinton__Q8__009`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 19,2 ≠ 19,4.

### Fiche `eau-de-quinton__Q8__010`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 19,2 ≠ 19,4.

### Fiche `eau-de-quinton__Q8__011`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,3.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord.

### Fiche `eau-de-quinton__Q8__012`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(CQuinton) ≈ 0,6 g/L.
    → à la place, l'élève commet cette erreur : Mélange mL et L dans les rapports.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `eau-de-quinton__Q8__013`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,3.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 19,2 ≠ 19,4.

### Fiche `eau-de-quinton__Q8__014`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord.

### Fiche `eau-de-quinton__Q8__015`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(CQuinton) ≈ 0,6 g/L.
    → à la place, l'élève commet cette erreur : Mélange mL et L dans les rapports.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord.

### Fiche `eau-de-quinton__Q8__016`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord.

### Fiche `eau-de-quinton__Q8__017`
Question Q8 (0,75 pt) : Vérifier si la concentration trouvée est en accord avec celle de l'eau de mer bretonne (19,4 g/L).
Corrigé (pour toi seulement) : u = 19,2×√((0,02/10,0)² + (0,5/18,0)² + (0,002/0,300)²) ≈ 0,55 → 0,6 g/L ; z = |19,2 − 19,4|/0,6 ≈ 0,3 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(CQuinton) ≈ 0,6 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord.

---
## Exercice : Étude d'un herbicide
Contexte et données : Acide pélargonique = acide nonanoïque C8H17COOH (9 carbones, groupe carboxyle). Concentration en masse indiquée par le fabricant : 43,06 g/L ; M = 158 g/mol ; u(cm) = 1,2 g/L ; compatibilité si |x − xref|/u(x) ≤ 2. Matériel : fioles jaugées de 50,0 / 100,0 / 200,0 mL ; pipettes jaugées de 2,0 / 5,0 / 10,0 / 20,0 mL ; éprouvettes ; soude C = 1,00×10^−2 mol/L. Solution S = herbicide dilué 10 fois ; VS = 5,0 mL titrés. Courbe pH-métrique : la méthode des tangentes (ou le maximum de la dérivée) donne VE = 14,4 mL et pH à l'équivalence ≈ 8,6. Indicateurs : hélianthine 3,2–4,4 (rouge/jaune) ; BBT 6,0–7,6 (jaune/bleu) ; indicateur TA 8,2–9,8 (incolore/rose).

### Fiche `etude-d-un-herbicide__Q1__002`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9 carbones : préfixe non.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.

### Fiche `etude-d-un-herbicide__Q1__003`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9 carbones : préfixe non.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `etude-d-un-herbicide__Q1__004`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9 carbones : préfixe non.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle : acide …oïque.

### Fiche `etude-d-un-herbicide__Q1__005`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9 carbones : préfixe non.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle : acide …oïque.

### Fiche `etude-d-un-herbicide__Q1__006`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9 carbones : préfixe non.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.

### Fiche `etude-d-un-herbicide__Q1__007`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9 carbones : préfixe non.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.
    → à la place, l'élève commet cette erreur : Associe le suffixe à un alcool.

### Fiche `etude-d-un-herbicide__Q1__008`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9 carbones : préfixe non.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.

### Fiche `etude-d-un-herbicide__Q1__009`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9 carbones : préfixe non.
    → à la place, l'élève commet cette erreur : Compte 8 carbones (oubli du C du COOH).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle : acide …oïque.

### Fiche `etude-d-un-herbicide__Q1__010`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9 carbones : préfixe non.
    → à la place, l'élève commet cette erreur : Compte 8 carbones (oubli du C du COOH).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle : acide …oïque.

### Fiche `etude-d-un-herbicide__Q1__011`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9 carbones : préfixe non.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle : acide …oïque.

### Fiche `etude-d-un-herbicide__Q1__012`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9 carbones : préfixe non.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.
    → à la place, l'élève commet cette erreur : Associe le suffixe à un alcool.

### Fiche `etude-d-un-herbicide__Q1__013`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9 carbones : préfixe non.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `etude-d-un-herbicide__Q1__014`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9 carbones : préfixe non.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle : acide …oïque.

### Fiche `etude-d-un-herbicide__Q1__015`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9 carbones : préfixe non.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.
    → à la place, l'élève commet cette erreur : Associe le suffixe à un alcool.

### Fiche `etude-d-un-herbicide__Q1__016`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9 carbones : préfixe non.
    → à la place, l'élève commet cette erreur : Compte 8 carbones (oubli du C du COOH).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.
    → à la place, l'élève commet cette erreur : Associe le suffixe à un alcool.

### Fiche `etude-d-un-herbicide__Q1__017`
Question Q1 (0,5 pt) : Justifier le nom « acide nonanoïque ».
Corrigé (pour toi seulement) : Chaîne de 9 atomes de carbone (préfixe non) et groupe carboxyle COOH (famille des acides carboxyliques, « acide …oïque »).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9 carbones : préfixe non.
    → à la place, l'élève commet cette erreur : Compte 8 carbones (oubli du C du COOH).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle : acide …oïque.
    → à la place, l'élève commet cette erreur : Associe le suffixe à un alcool.

### Fiche `etude-d-un-herbicide__Q2__002`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 : Vfiole = 10·Vpipette.
    → à la place, l'élève commet cette erreur : Pipette de 10 mL et fiole de 200 mL (facteur 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée adaptées.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__003`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 : Vfiole = 10·Vpipette.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__004`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__005`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__006`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__007`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__008`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 : Vfiole = 10·Vpipette.
    → à la place, l'élève commet cette erreur : Pipette de 10 mL et fiole de 200 mL (facteur 20).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `etude-d-un-herbicide__Q2__009`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__010`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 : Vfiole = 10·Vpipette.
    → à la place, l'élève commet cette erreur : Pipette de 10 mL et fiole de 200 mL (facteur 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée adaptées.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__011`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__012`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 : Vfiole = 10·Vpipette.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `etude-d-un-herbicide__Q2__013`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 : Vfiole = 10·Vpipette.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.
