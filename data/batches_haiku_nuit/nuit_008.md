# Lot 008 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_008.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Analyse d'un comprimé d'aspirine
Contexte et données : Comprimé d'aspirine 500 mg saisi par les douanes. L'aspirine contient un groupe carboxyle (COOH) et un groupe ester (COO–C) sur un cycle benzénique. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; O–H alcool 3 200–3 400 ; C=O ester 1 700–1 740 ; C=O acide 1 680–1 710 (fines). Le spectre de l'échantillon présente une bande large entre 2 500 et 3 200 cm^−1 et des bandes fortes et fines vers 1 700 cm^−1. Solution S : comprimé dissous dans V = 500,0 mL ; Va = 20,0 mL titrés par la soude Cb = 1,00×10^−2 mol/L, préparée à partir de C0 = 5,00×10^−2 mol/L. Verrerie : fioles jaugées 50,0 / 100,0 / 200,0 mL ; pipettes jaugées 1,0 / 2,0 / 10,0 / 25,0 mL. Courbe pH-métrique : la méthode des tangentes donne VE ≈ 8,8 mL. Tolérance de la pharmacopée : ±15 % de la masse affichée ; M(aspirine) = 180,2 g/mol.

### Fiche `analyse-d-un-comprime__Q7__002`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(AH) = Cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non commercialisable.

### Fiche `analyse-d-un-comprime__Q7__003`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(AH) = Cb·VE.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
    → à la place, l'élève commet cette erreur : Oublie le facteur 25 (masse ≈ 16 mg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle 425–575 mg.
    → à la place, l'élève commet cette erreur : Calcule ±15 mg au lieu de ±15 %.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non commercialisable.
    → à la place, l'élève commet cette erreur : Conclut commercialisable malgré m < 425 mg.

### Fiche `analyse-d-un-comprime__Q7__004`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(AH) = Cb·VE.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle 425–575 mg.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non commercialisable.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `analyse-d-un-comprime__Q7__005`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(AH) = Cb·VE.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,40 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle 425–575 mg.
    → à la place, l'élève commet cette erreur : Calcule ±15 mg au lieu de ±15 %.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non commercialisable.
    → à la place, l'élève commet cette erreur : Conclut commercialisable malgré m < 425 mg.

### Fiche `analyse-d-un-comprime__Q7__006`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(AH) = Cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non commercialisable.

### Fiche `analyse-d-un-comprime__Q7__007`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(AH) = Cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non commercialisable.
    → à la place, l'élève commet cette erreur : Conclut commercialisable malgré m < 425 mg.

### Fiche `analyse-d-un-comprime__Q7__008`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(AH) = Cb·VE.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,40 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non commercialisable.

### Fiche `analyse-d-un-comprime__Q7__009`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(AH) = Cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non commercialisable.

### Fiche `analyse-d-un-comprime__Q7__010`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(AH) = Cb·VE.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non commercialisable.

### Fiche `analyse-d-un-comprime__Q7__011`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(AH) = Cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non commercialisable.

### Fiche `analyse-d-un-comprime__Q7__012`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(AH) = Cb·VE.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
    → à la place, l'élève commet cette erreur : Oublie le facteur 25 (masse ≈ 16 mg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle 425–575 mg.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non commercialisable.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `analyse-d-un-comprime__Q7__013`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(AH) = Cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non commercialisable.

### Fiche `analyse-d-un-comprime__Q7__014`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(AH) = Cb·VE.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non commercialisable.
    → à la place, l'élève commet cette erreur : Conclut commercialisable malgré m < 425 mg.

### Fiche `analyse-d-un-comprime__Q7__015`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(AH) = Cb·VE.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,40 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intervalle 425–575 mg.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non commercialisable.
    → à la place, l'élève commet cette erreur : Conclut commercialisable malgré m < 425 mg.

### Fiche `analyse-d-un-comprime__Q7__016`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(AH) = Cb·VE.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
    → à la place, l'élève commet cette erreur : Oublie le facteur 25 (masse ≈ 16 mg).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,40 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non commercialisable.
    → à la place, l'élève commet cette erreur : Conclut commercialisable malgré m < 425 mg.

### Fiche `analyse-d-un-comprime__Q7__017`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(AH) = Cb·VE.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,40 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non commercialisable.

---
## Exercice : Au bonheur des hippocampes
Contexte et données : Aquarium fermé par un couvercle, parois et couvercle en plexiglas : H = 0,40 m ; L = 0,60 m ; P = 0,40 m ; épaisseur e = 8,0×10^−3 m ; λPMMA = 0,17 W·m^−1·°C^−1. Eau souhaitée à 26 °C (hippocampes : entre 24 et 28 °C) ; air ambiant constant à 20 °C. Φ = Δθ/Rth ; Rth = e/(ST·λ) ; conduction par les 4 parois latérales et le couvercle seulement (pas le fond). Puissance solaire absorbée PS ≈ 30 W, chauffage électrique coupé. Équation : m·c·dθ/dt + θ/Rth = θair/Rth + PS ; solution θ(t) = θ0·e^(−t/τ) + (θair + Rth·PS)·(1 − e^(−t/τ)), τ = m·c·Rth. Données : m = 100 kg ; c = 3 930 J·kg^−1·°C^−1 ; θ0 = 26 °C ; Rth = 0,046 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q1__002`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__003`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `au-bonheur-des-hippocampes__Q1__004`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `au-bonheur-des-hippocampes__Q1__005`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement.
    → à la place, l'élève commet cette erreur : N'en cite que deux.

### Fiche `au-bonheur-des-hippocampes__Q1__006`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__007`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__008`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__009`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__010`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__011`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__012`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__013`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__014`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement.
    → à la place, l'élève commet cette erreur : N'en cite que deux.

### Fiche `au-bonheur-des-hippocampes__Q1__015`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__016`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.

### Fiche `au-bonheur-des-hippocampes__Q1__017`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `au-bonheur-des-hippocampes__Q2__002`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 20 °C.
    → à la place, l'élève commet cette erreur : Répond 0 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.

### Fiche `au-bonheur-des-hippocampes__Q2__003`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 20 °C.
    → à la place, l'élève commet cette erreur : Répond 0 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Pas d'explication.

### Fiche `au-bonheur-des-hippocampes__Q2__004`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 20 °C.
    → à la place, l'élève commet cette erreur : Répond 0 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Pas d'explication.

### Fiche `au-bonheur-des-hippocampes__Q2__005`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 20 °C.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.

### Fiche `au-bonheur-des-hippocampes__Q2__006`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.

### Fiche `au-bonheur-des-hippocampes__Q2__007`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `au-bonheur-des-hippocampes__Q2__008`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Pas d'explication.

### Fiche `au-bonheur-des-hippocampes__Q2__009`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `au-bonheur-des-hippocampes__Q2__010`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Pas d'explication.

### Fiche `au-bonheur-des-hippocampes__Q2__011`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `au-bonheur-des-hippocampes__Q2__012`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.

### Fiche `au-bonheur-des-hippocampes__Q2__013`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 20 °C.
    → à la place, l'élève commet cette erreur : Répond 0 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Pas d'explication.

### Fiche `au-bonheur-des-hippocampes__Q2__014`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 20 °C.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Pas d'explication.

### Fiche `au-bonheur-des-hippocampes__Q2__015`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.
    → à la place, l'élève commet cette erreur : Pas d'explication.

### Fiche `au-bonheur-des-hippocampes__Q2__016`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.

### Fiche `au-bonheur-des-hippocampes__Q2__017`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.

### Fiche `au-bonheur-des-hippocampes__Q3__002`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ST = 1,04 m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__003`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.
