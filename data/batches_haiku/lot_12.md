# Lot 12 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_12.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le satellite TESS
Contexte et données : Système TOI 270 : étoile E et exoplanètes 1 et 2 en orbites circulaires uniformes. G = 6,67×10^−11 SI ; petits angles : sin α ≈ tan α ≈ α. Données : R1 = 6,77×10^6 km ; R2 = 1,08×10^7 km ; T2 = 11,4 jours ; rE = 2,63×10^5 km ; ME = 7,68×10^29 kg. Référentiel centré sur E, galiléen ; repère de Frenet (P, uT, uN), uN dirigé vers E. Transit de l'exoplanète 1 : ΔPlum = (r1/rE)² ; lecture sur la figure 3 : ΔPlum ≈ 0,004 ; le transit (angle α balayé) dure environ 0,8 h ; figure 2 : sin α = (r1 + rE)/R1.

### Fiche `le-satellite-tess__Q6__001`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Appui sur la relation (r1 au numérateur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus grande exoplanète ⇒ ΔPlum plus grande.

### Fiche `le-satellite-tess__Q7__000`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q7__001`
Question Q7 (0,5 pt) : Vérifier que r1 ≈ 1,7×10^4 km.
Corrigé (pour toi seulement) : Lecture ΔPlum ≈ 0,004 ; r1 = rE·√ΔPlum = 2,63×10^5×√0,004 ≈ 1,7×10^4 km.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔPlum ≈ 0,004.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : r1 = rE·√ΔPlum ≈ 1,7×10^4 km.

### Fiche `le-satellite-tess__Q8__000`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée du transit ≈ 0,8 h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ (r1 + rE)/R1 (petits angles).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : 2π parcouru en T1.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec Q5 (5,66 jours).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `le-satellite-tess__Q8__001`
Question Q8 (1,25 pt) : Avec les figures 2 et 3 (α petit), estimer T1 déduite des observations. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'angle α = (r1 + rE)/R1 est balayé en 0,8 h. Proportionnalité avec 2π : T1 = 0,8×2π·R1/(r1 + rE) = 0,8×2π×6,77×10^6/(1,7×10^4 + 2,63×10^5) ≈ 1,2×10^2 h ≈ 5,1 jours, proche des 5,66 jours de Q5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée du transit ≈ 0,8 h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ (r1 + rE)/R1 (petits angles).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : 2π parcouru en T1.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5 jours.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec Q5 (5,66 jours).

---
## Exercice : Le Schweppes : un bon antipaludique ?
Contexte et données : Traitement du paludisme : 3 prises par jour de 8 mg de quinine par kg de masse corporelle, pendant 7 jours. Quinine : M = 324 g/mol ; la molécule contient un groupe hydroxyle OH ; dibase Q de pKA 4,4 et 9,0 (formes QH2^2+, QH+, Q). Le spectre d'émission de fluorescence d'une solution acidifiée de quinine est maximal vers 450 nm. Sous UV : QH2^2+ fluorescence bleue, QH+ violette, Q non fluorescente. If = K·I0·C. Étalonnage : solution mère S0 à C0 = 1,30×10^−5 mol/L ; étalons de Vf = 10,0 mL : S1 5,20×10^−6 → 728 ; S2 3,25×10^−6 → 480 ; S3 1,68×10^−6 → 253 ; S4 1,30×10^−6 → 219 ; S5 0,65×10^−6 → 116 (If en u.a.). La courbe If = f(C) est une droite passant par l'origine. Schweppes dilué 100 fois : If = 319 u.a., ce qui se lit C ≈ 2,2×10^−6 mol/L. Limite pour les boissons tonic : 100 mg/L. Partie B : 20,0 mL de Schweppes dégazé titrés par la soude CB = 0,100 mol/L ; AH3 + 3HO− → A^3− + 3H2O ; VBéq = 13,2 mL (maximum de la dérivée), pHéq ≈ 8,3. Couples CO2,H2O/HCO3− et HCO3−/CO3^2−. Concentration maximale admissible en acide citrique : 7,8×10^−2 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q10__001`
Question Q10 (0,5 pt) : Sélectionner les qualités que doit posséder la réaction support du titrage (lente, rapide, unique, multiple, totale, non totale).
Corrigé (pour toi seulement) : Rapide, unique et totale.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapide, unique, totale (les trois).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q11__000`
Question Q11 (0,5 pt) : Justifier la nécessité de dégazer la boisson avant le titrage.
Corrigé (pour toi seulement) : Le CO2 dissous est l'acide du couple CO2,H2O/HCO3− ; il réagirait avec HO− et fausserait le titrage de l'acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le CO2 dissous est un acide.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il consommerait des HO− : volume équivalent faussé.
    → à la place, l'élève commet cette erreur : Ne dit pas en quoi le titrage serait faussé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q11__001`
Question Q11 (0,5 pt) : Justifier la nécessité de dégazer la boisson avant le titrage.
Corrigé (pour toi seulement) : Le CO2 dissous est l'acide du couple CO2,H2O/HCO3− ; il réagirait avec HO− et fausserait le titrage de l'acide citrique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le CO2 dissous est un acide.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il consommerait des HO− : volume équivalent faussé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q12__000`
Question Q12 (1 pt) : Déterminer, en détaillant la démarche, la concentration CA en acide citrique (VBéq = 13,2 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(AH3) = n(HO−)/3 ⇒ CA·VA = CB·VBéq/3 ⇒ CA = 0,100×13,2/(3×20,0) ≈ 2,20×10^−2 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition de l'équivalence (proportions stœchiométriques).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VBéq = 13,2 mL (méthode de la dérivée ou des tangentes).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = CB·VBéq/(3·VA).
    → à la place, l'élève commet cette erreur : Multiplie par 3 au lieu de diviser.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 2,2×10^−2 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q12__001`
Question Q12 (1 pt) : Déterminer, en détaillant la démarche, la concentration CA en acide citrique (VBéq = 13,2 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(AH3) = n(HO−)/3 ⇒ CA·VA = CB·VBéq/3 ⇒ CA = 0,100×13,2/(3×20,0) ≈ 2,20×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition de l'équivalence (proportions stœchiométriques).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VBéq = 13,2 mL (méthode de la dérivée ou des tangentes).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = CB·VBéq/(3·VA).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA ≈ 2,2×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q13__001`
Question Q13 (0,5 pt) : Comparer CA à la concentration maximale admissible (7,8×10^−2 mol/L).
Corrigé (pour toi seulement) : 2,2×10^−2 < 7,8×10^−2 mol/L : la limite n'est pas dépassée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison explicite.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conforme.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__000`
Question Q14 (0,75 pt) : Indiquer, en justifiant, si la quinine peut servir d'indicateur coloré (sous UV) pour ce titrage.
Corrigé (pour toi seulement) : Un indicateur doit changer de couleur au pH de l'équivalence (≈ 8,3). La quinine perd sa fluorescence violette au-delà de pH 9,0, donc un peu après l'équivalence : elle n'est pas parfaitement adaptée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La zone de virage doit contenir pHéq.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq ≈ 8,3.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Changement à pH 9,0 > 8,3 : imparfaitement adaptée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q14__001`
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

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__000`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle présent.
    → à la place, l'élève commet cette erreur : Cite le groupe carbonyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des alcools (suffixe -ol).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q1__001`
Question Q1 (0,5 pt) : Justifier le suffixe « -ol » dans le nom officiel de la quinine.
Corrigé (pour toi seulement) : La molécule possède un groupe hydroxyle OH, caractéristique de la famille des alcools.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle présent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des alcools (suffixe -ol).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__000`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lumière bleue.
    → à la place, l'élève commet cette erreur : Annonce une lumière jaune (couleur complémentaire).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__001`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lumière bleue.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__000`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières à 4,4 et 9,0.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleurs bleue / violette / aucune.
    → à la place, l'élève commet cette erreur : Attribue le violet à QH2^2+.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__001`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
    → à la place, l'élève commet cette erreur : Ordre inversé (Q prédomine à pH acide).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleurs bleue / violette / aucune.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__000`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : C0·V0 = C4·V4.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 1,00 mL.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__001`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : C0·V0 = C4·V4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__000`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__000`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Invoque la loi de Beer-Lambert sans lien avec la relation donnée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__001`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__000`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture Cf ≈ 2,2×10^−6 mol/L.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 100.
    → à la place, l'élève commet cette erreur : Divise par 100.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 2,2×10^−4 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__001`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 100.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__000`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
    → à la place, l'élève commet cette erreur : Compare des g/L à des mg/L sans conversion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inférieur à 100 mg/L : respecté.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__001`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q9__001`
Question Q9 (1 pt) : Expliquer si une personne de 50 kg peut utiliser le Schweppes pour traiter le paludisme. (Résolution de problème.)
Corrigé (pour toi seulement) : Une prise = 8×50 = 400 mg de quinine. Volume nécessaire = 400/71 ≈ 5,6 L par prise, trois fois par jour : irréaliste, le Schweppes ne permet pas de traiter le paludisme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse par prise : 400 mg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = m/Cm.
    → à la place, l'élève commet cette erreur : V = Cm/m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 5,6 L par prise.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Irréaliste (3 prises par jour) : non.
    → à la place, l'élève commet cette erreur : Conclut que c'est possible.

---
## Exercice : Le trombone de Koenig
Contexte et données : Deux tubes en U (un fixe, un mobile) ; un haut-parleur émet un son de fréquence fixe, un microphone relié à un oscilloscope mesure le signal en sortie. Ondes de même amplitude, sans amortissement. Décalage nul : chemins de même longueur. Expérience 1 : tube décalé de d ; expérience 2 : tube décalé de D. Figure 4 (oscilloscope) : CH1 (GBF) de grande amplitude, CH2 (microphone) d'amplitude quasi nulle ; l'expérience 1 correspond à une opposition de phase au niveau du microphone. Quand le tube mobile est tiré de D, chaque onde du tube mobile parcourt 2D de plus. D1 = 4,35 cm (plus petit décalage donnant des interférences constructives) pour f = 4 032 Hz. Programme Python (figure 5) : les lignes 8 et 9 forment une boucle qui calcule, pour chaque couple (Dk, k) mesuré, la célérité v = 2·Dk·f/k et l'ajoute à une liste ; Vson est ensuite la moyenne de ces valeurs ; la ligne 16 doit calculer Lambda.

### Fiche `le-trombone-de-koenig__Q1__000`
Question Q1 (0,5 pt) : Justifier en quoi le trombone de Koenig vérifie les conditions nécessaires à l'observation d'interférences au niveau du microphone.
Corrigé (pour toi seulement) : Les deux ondes proviennent de la même source : elles ont la même fréquence et un déphasage constant (ondes cohérentes).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même fréquence (même source).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Déphasage constant (ondes cohérentes).

### Fiche `le-trombone-de-koenig__Q1__001`
Question Q1 (0,5 pt) : Justifier en quoi le trombone de Koenig vérifie les conditions nécessaires à l'observation d'interférences au niveau du microphone.
Corrigé (pour toi seulement) : Les deux ondes proviennent de la même source : elles ont la même fréquence et un déphasage constant (ondes cohérentes).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même fréquence (même source).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Déphasage constant (ondes cohérentes).
    → à la place, l'élève commet cette erreur : Exige que les ondes soient en phase.

### Fiche `le-trombone-de-koenig__Q2__000`
Question Q2 (0,75 pt) : Préciser le type d'interférences observé sur la figure 4 et justifier s'il est associé à l'expérience 1 ou à l'expérience 2.
Corrigé (pour toi seulement) : Signal du microphone d'amplitude quasi nulle : interférences destructives (ondes en opposition de phase), associées à l'expérience 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Amplitude du signal du microphone quasi nulle.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interférences destructives.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expérience 1 (opposition de phase).

### Fiche `le-trombone-de-koenig__Q2__001`
Question Q2 (0,75 pt) : Préciser le type d'interférences observé sur la figure 4 et justifier s'il est associé à l'expérience 1 ou à l'expérience 2.
Corrigé (pour toi seulement) : Signal du microphone d'amplitude quasi nulle : interférences destructives (ondes en opposition de phase), associées à l'expérience 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amplitude du signal du microphone quasi nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interférences destructives.
    → à la place, l'élève commet cette erreur : Annonce des interférences constructives.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expérience 1 (opposition de phase).

### Fiche `le-trombone-de-koenig__Q3__000`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le chemin est allongé de D de chaque côté du U.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = 2D.
    → à la place, l'élève commet cette erreur : δ = D/2.

### Fiche `le-trombone-de-koenig__Q3__001`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le chemin est allongé de D de chaque côté du U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = 2D.

### Fiche `le-trombone-de-koenig__Q4__000`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : δ = k/λ.

### Fiche `le-trombone-de-koenig__Q4__001`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : δ = k/λ.

### Fiche `le-trombone-de-koenig__Q5__000`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = v/f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dk = k·v/(2f).

### Fiche `le-trombone-de-koenig__Q5__001`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dk = k·v/(2f).

### Fiche `le-trombone-de-koenig__Q6__000`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Prend k = 2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 351 m/s (D converti en m).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-trombone-de-koenig__Q6__001`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Prend k = 2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Aucun regard critique.

### Fiche `le-trombone-de-koenig__Q7__000`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Boucle sur toutes les mesures.
    → à la place, l'élève commet cette erreur : Paraphrase le code sans expliquer son intérêt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).
    → à la place, l'élève commet cette erreur : Dit que ces lignes « affichent le graphique ».

### Fiche `le-trombone-de-koenig__Q7__001`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q8__000`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `le-trombone-de-koenig__Q8__001`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation λ = v/f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).

---
## Exercice : Les pluies acides
Contexte et données : M(CaCO3) = 100,1 g/mol ; M(SO2) = 64,1 g/mol ; R = 8,31 J·K^−1·mol^−1 ; c° = 1 mol/L. Pluie non polluée : pH ≈ 5,6 ; [CO2(aq)] = 1,3×10^−5 mol/L à l'équilibre. Figure 1 (distribution) : les courbes de CO2(aq) et HCO3− se croisent à pH ≈ 6,3–6,4. Acide nitrique : solution commerciale c0 = 15,2 mol/L diluée 400 fois pour obtenir 2,00 L ; pH mesuré : 1,42. Simulation : fiole de 330 mL avec 50 mL d'acide chlorhydrique (volume de gaz 280 mL), T = 295 K, 2,0 g de CaCO3. Expérience 1 : HCl à 1,0×10^−1 mol/L, CaCO3 en poudre, t1/2 à déterminer ; expérience 2 : 2,0×10^−1 mol/L, poudre, t1/2 = 80 s ; expérience 3 : 2,0×10^−1 mol/L, morceaux, t1/2 = 1,6×10^3 s. CaCO3 + 2H3O+ → CO2(g) + Ca2+ + 3H2O, totale ; pCO2 = n·R·T/V. Figure 3 (expérience 1) : pCO2 tend vers 2,2×10^4 Pa ; pCO2 = 1,1×10^4 Pa à t ≈ 250 s. Normes SO2 : objectif de qualité 50 µg/m³ (moyenne annuelle) ; valeur limite 125 µg/m³ (moyenne journalière) ; seuil d'information 300 µg/m³ (moyenne horaire). 18,5 m³ d'air barbotés pendant 7 jours dans H2O2 (en excès) : H2O2 + SO2 + 2H2O → 2H3O+ + SO4^2− ; titrage par la soude cb = 1,0×10^−2 mol/L, VE = 4,0 mL.

### Fiche `les-pluies-acides-2__Q10__000`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien avec la dégradation des bâtiments.

### Fiche `les-pluies-acides-2__Q10__001`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur identifié (concentration ou surface de contact).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien avec la dégradation des bâtiments.

### Fiche `les-pluies-acides-2__Q11__000`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__001`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q12__000`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équivalence : n(H3O+) = cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = 2,0×10^−5 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux normes (> 50, < 125).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critique des hypothèses (absorption totale, moyenne sur 7 jours).
