# Lot 110 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_110.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le Schweppes : un bon antipaludique ?
Contexte et données : Traitement du paludisme : 3 prises par jour de 8 mg de quinine par kg de masse corporelle, pendant 7 jours. Quinine : M = 324 g/mol ; la molécule contient un groupe hydroxyle OH ; dibase Q de pKA 4,4 et 9,0 (formes QH2^2+, QH+, Q). Le spectre d'émission de fluorescence d'une solution acidifiée de quinine est maximal vers 450 nm. Sous UV : QH2^2+ fluorescence bleue, QH+ violette, Q non fluorescente. If = K·I0·C. Étalonnage : solution mère S0 à C0 = 1,30×10^−5 mol/L ; étalons de Vf = 10,0 mL : S1 5,20×10^−6 → 728 ; S2 3,25×10^−6 → 480 ; S3 1,68×10^−6 → 253 ; S4 1,30×10^−6 → 219 ; S5 0,65×10^−6 → 116 (If en u.a.). La courbe If = f(C) est une droite passant par l'origine. Schweppes dilué 100 fois : If = 319 u.a., ce qui se lit C ≈ 2,2×10^−6 mol/L. Limite pour les boissons tonic : 100 mg/L. Partie B : 20,0 mL de Schweppes dégazé titrés par la soude CB = 0,100 mol/L ; AH3 + 3HO− → A^3− + 3H2O ; VBéq = 13,2 mL (maximum de la dérivée), pHéq ≈ 8,3. Couples CO2,H2O/HCO3− et HCO3−/CO3^2−. Concentration maximale admissible en acide citrique : 7,8×10^−2 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q13__014`
Question Q13 (0,5 pt) : Comparer CA à la concentration maximale admissible (7,8×10^−2 mol/L).
Corrigé (pour toi seulement) : 2,2×10^−2 < 7,8×10^−2 mol/L : la limite n'est pas dépassée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison explicite.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conforme.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q13__015`
Question Q13 (0,5 pt) : Comparer CA à la concentration maximale admissible (7,8×10^−2 mol/L).
Corrigé (pour toi seulement) : 2,2×10^−2 < 7,8×10^−2 mol/L : la limite n'est pas dépassée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison explicite.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conforme.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q13__016`
Question Q13 (0,5 pt) : Comparer CA à la concentration maximale admissible (7,8×10^−2 mol/L).
Corrigé (pour toi seulement) : 2,2×10^−2 < 7,8×10^−2 mol/L : la limite n'est pas dépassée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison explicite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conforme.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q13__017`
Question Q13 (0,5 pt) : Comparer CA à la concentration maximale admissible (7,8×10^−2 mol/L).
Corrigé (pour toi seulement) : 2,2×10^−2 < 7,8×10^−2 mol/L : la limite n'est pas dépassée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison explicite.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conforme.
    → à la place, l'élève commet cette erreur : Conclut non conforme par erreur de lecture des puissances de 10.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__002`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq ≈ 8,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__003`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La zone de virage doit contenir pHéq.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq ≈ 8,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.
    → à la place, l'élève commet cette erreur : Utilise la frontière 4,4.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__004`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La zone de virage doit contenir pHéq.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq ≈ 8,3.
    → à la place, l'élève commet cette erreur : Suppose pHéq = 7.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__005`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq ≈ 8,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.
    → à la place, l'élève commet cette erreur : Utilise la frontière 4,4.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__006`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La zone de virage doit contenir pHéq.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq ≈ 8,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__007`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La zone de virage doit contenir pHéq.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq ≈ 8,3.
    → à la place, l'élève commet cette erreur : Suppose pHéq = 7.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.
    → à la place, l'élève commet cette erreur : Utilise la frontière 4,4.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__008`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La zone de virage doit contenir pHéq.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq ≈ 8,3.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__009`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq ≈ 8,3.
    → à la place, l'élève commet cette erreur : Suppose pHéq = 7.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__010`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq ≈ 8,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__011`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq ≈ 8,3.
    → à la place, l'élève commet cette erreur : Suppose pHéq = 7.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.
    → à la place, l'élève commet cette erreur : Utilise la frontière 4,4.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__012`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq ≈ 8,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__013`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq ≈ 8,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__014`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq ≈ 8,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__015`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq ≈ 8,3.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__016`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq ≈ 8,3.
    → à la place, l'élève commet cette erreur : Suppose pHéq = 7.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__017`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La zone de virage doit contenir pHéq.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq ≈ 8,3.
    → à la place, l'élève commet cette erreur : Suppose pHéq = 7.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.
    → à la place, l'élève commet cette erreur : Utilise la frontière 4,4.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__002`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__003`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle présent.
    → à la place, l'élève commet cette erreur : Cite le groupe carbonyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__004`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle présent.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des alcools (suffixe -ol).
    → à la place, l'élève commet cette erreur : Associe -ol aux phénols ou aux acides.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__005`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des alcools (suffixe -ol).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__006`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle présent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__007`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__008`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle présent.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des alcools (suffixe -ol).
    → à la place, l'élève commet cette erreur : Associe -ol aux phénols ou aux acides.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__009`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__010`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle présent.
    → à la place, l'élève commet cette erreur : Cite le groupe carbonyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__011`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des alcools (suffixe -ol).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__012`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des alcools (suffixe -ol).
    → à la place, l'élève commet cette erreur : Associe -ol aux phénols ou aux acides.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__013`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle présent.
    → à la place, l'élève commet cette erreur : Cite le groupe carbonyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des alcools (suffixe -ol).
    → à la place, l'élève commet cette erreur : Associe -ol aux phénols ou aux acides.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__014`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__015`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__016`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__017`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle présent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__002`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Maximum vers 450 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__003`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Maximum vers 450 nm.
    → à la place, l'élève commet cette erreur : Ne lit pas le spectre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lumière bleue.
    → à la place, l'élève commet cette erreur : Annonce une lumière jaune (couleur complémentaire).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__004`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__005`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lumière bleue.
    → à la place, l'élève commet cette erreur : Annonce une lumière jaune (couleur complémentaire).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__006`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Maximum vers 450 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__007`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__008`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Maximum vers 450 nm.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__009`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__010`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__011`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Maximum vers 450 nm.
    → à la place, l'élève commet cette erreur : Ne lit pas le spectre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__012`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Maximum vers 450 nm.
    → à la place, l'élève commet cette erreur : Ne lit pas le spectre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__013`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__014`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Maximum vers 450 nm.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lumière bleue.
    → à la place, l'élève commet cette erreur : Annonce une lumière jaune (couleur complémentaire).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__015`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.
