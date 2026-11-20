# Lot 005 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_005.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Acidité totale d'un vin
Contexte et données : L'acide tartrique possède deux groupes hydroxyle (OH) et deux groupes carboxyle (COOH). Données : pKA(H2CO3/HCO3−) = 6,4 ; pKA(HCO3−/CO3^2−) = 10,3 ; M(H2SO4) = 98,1 g/mol ; M(acide tartrique) = 150,0 g/mol. Indicateurs : jaune d'alizarine R 1,9–3,3 ; bleu de bromothymol 6,0–7,6 ; phénolphtaléine 8,2–10,0. u(moyenne) = s/√n ; comparaison : |Xmes − Xref|/u. Le vin est dégazé sous vide pour éliminer l'acide carbonique, puis titré par la soude ; l'équivalence est atteinte à pH = 7,0 ; pH du vin entre 2,70 et 3,70. Acidité totale AT = concentration en masse équivalente en H2SO4 ; réglementation : 3,0 à 6,0 g/L. H2SO4 + 2HO− → SO4^2− + 2H2O ; CB = 0,100 mol/L ; VA = 5,0 mL ; VB = 3,5 mL. Valeur souhaitée par le viticulteur : 3,45 g/L. Dix mesures (g/L) : 3,41 ; 3,38 ; 3,52 ; 3,45 ; 3,43 ; 3,45 ; 3,44 ; 3,41 ; 3,42 ; 3,40 (écart-type s ≈ 3,84×10^−2). En Alsace, AT est exprimée en équivalent acide tartrique (diacide H2A) : propositions a. 3,0–6,0 g/L ; b. 4,6–9,2 g/L ; c. 1,8–3,2 g/L.

### Fiche `acidite-totale-d-un-vin__Q6__012`
Question Q6 (0,75 pt) : Déterminer l'acidité totale AT du vin (VA = 5,0 mL, VB = 3,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : CA·VA = CB·VB/2 ⇒ CA = 0,100×3,5/(2×5,0) = 3,5×10^−2 mol/L ; AT = CA·M(H2SO4) = 3,5×10^−2×98,1 ≈ 3,4 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (AT ≈ 6,9 g/L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = 3,5×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AT ≈ 3,4 g/L.
    → à la place, l'élève commet cette erreur : Utilise la masse molaire de l'acide tartrique.

### Fiche `acidite-totale-d-un-vin__Q6__013`
Question Q6 (0,75 pt) : Déterminer l'acidité totale AT du vin (VA = 5,0 mL, VB = 3,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : CA·VA = CB·VB/2 ⇒ CA = 0,100×3,5/(2×5,0) = 3,5×10^−2 mol/L ; AT = CA·M(H2SO4) = 3,5×10^−2×98,1 ≈ 3,4 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence avec le facteur 2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = 3,5×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AT ≈ 3,4 g/L.

### Fiche `acidite-totale-d-un-vin__Q6__014`
Question Q6 (0,75 pt) : Déterminer l'acidité totale AT du vin (VA = 5,0 mL, VB = 3,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : CA·VA = CB·VB/2 ⇒ CA = 0,100×3,5/(2×5,0) = 3,5×10^−2 mol/L ; AT = CA·M(H2SO4) = 3,5×10^−2×98,1 ≈ 3,4 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = 3,5×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AT ≈ 3,4 g/L.

### Fiche `acidite-totale-d-un-vin__Q6__015`
Question Q6 (0,75 pt) : Déterminer l'acidité totale AT du vin (VA = 5,0 mL, VB = 3,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : CA·VA = CB·VB/2 ⇒ CA = 0,100×3,5/(2×5,0) = 3,5×10^−2 mol/L ; AT = CA·M(H2SO4) = 3,5×10^−2×98,1 ≈ 3,4 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (AT ≈ 6,9 g/L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = 3,5×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AT ≈ 3,4 g/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `acidite-totale-d-un-vin__Q6__016`
Question Q6 (0,75 pt) : Déterminer l'acidité totale AT du vin (VA = 5,0 mL, VB = 3,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : CA·VA = CB·VB/2 ⇒ CA = 0,100×3,5/(2×5,0) = 3,5×10^−2 mol/L ; AT = CA·M(H2SO4) = 3,5×10^−2×98,1 ≈ 3,4 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence avec le facteur 2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = 3,5×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AT ≈ 3,4 g/L.

### Fiche `acidite-totale-d-un-vin__Q6__017`
Question Q6 (0,75 pt) : Déterminer l'acidité totale AT du vin (VA = 5,0 mL, VB = 3,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : CA·VA = CB·VB/2 ⇒ CA = 0,100×3,5/(2×5,0) = 3,5×10^−2 mol/L ; AT = CA·M(H2SO4) = 3,5×10^−2×98,1 ≈ 3,4 g/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (AT ≈ 6,9 g/L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = 3,5×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AT ≈ 3,4 g/L.

### Fiche `acidite-totale-d-un-vin__Q7__002`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `acidite-totale-d-un-vin__Q7__003`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__004`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).
    → à la place, l'élève commet cette erreur : Écrit 3,431 ± 0,0121.

### Fiche `acidite-totale-d-un-vin__Q7__005`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
    → à la place, l'élève commet cette erreur : Divise par n au lieu de √n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).
    → à la place, l'élève commet cette erreur : Écrit 3,431 ± 0,0121.

### Fiche `acidite-totale-d-un-vin__Q7__006`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__007`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
    → à la place, l'élève commet cette erreur : Divise par n au lieu de √n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__008`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).
    → à la place, l'élève commet cette erreur : Écrit 3,431 ± 0,0121.

### Fiche `acidite-totale-d-un-vin__Q7__009`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__010`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
    → à la place, l'élève commet cette erreur : Divise par n au lieu de √n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).
    → à la place, l'élève commet cette erreur : Écrit 3,431 ± 0,0121.

### Fiche `acidite-totale-d-un-vin__Q7__011`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
    → à la place, l'élève commet cette erreur : Divise par n au lieu de √n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__012`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__013`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__014`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
    → à la place, l'élève commet cette erreur : Divise par n au lieu de √n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).
    → à la place, l'élève commet cette erreur : Écrit 3,431 ± 0,0121.

### Fiche `acidite-totale-d-un-vin__Q7__015`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
    → à la place, l'élève commet cette erreur : Divise par n au lieu de √n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__016`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__017`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q8__002`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 (< 2), donc en accord.

### Fiche `acidite-totale-d-un-vin__Q8__003`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 (< 2), donc en accord.

### Fiche `acidite-totale-d-un-vin__Q8__004`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 (< 2), donc en accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 3,43 ≠ 3,45.

### Fiche `acidite-totale-d-un-vin__Q8__005`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 (< 2), donc en accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 3,43 ≠ 3,45.

### Fiche `acidite-totale-d-un-vin__Q8__006`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 (< 2), donc en accord.

### Fiche `acidite-totale-d-un-vin__Q8__007`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 (< 2), donc en accord.

### Fiche `acidite-totale-d-un-vin__Q8__008`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 (< 2), donc en accord.

### Fiche `acidite-totale-d-un-vin__Q8__009`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 (< 2), donc en accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 3,43 ≠ 3,45.

### Fiche `acidite-totale-d-un-vin__Q8__010`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 (< 2), donc en accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 3,43 ≠ 3,45.

### Fiche `acidite-totale-d-un-vin__Q8__011`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 (< 2), donc en accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 3,43 ≠ 3,45.

### Fiche `acidite-totale-d-un-vin__Q8__012`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 (< 2), donc en accord.

### Fiche `acidite-totale-d-un-vin__Q8__013`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 (< 2), donc en accord.

### Fiche `acidite-totale-d-un-vin__Q8__014`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 (< 2), donc en accord.

### Fiche `acidite-totale-d-un-vin__Q8__015`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1 (< 2), donc en accord.

### Fiche `acidite-totale-d-un-vin__Q8__016`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 (< 2), donc en accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 3,43 ≠ 3,45.

### Fiche `acidite-totale-d-un-vin__Q8__017`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 (< 2), donc en accord.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `acidite-totale-d-un-vin__Q9__002`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__003`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__004`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des masses molaires (150,0/98,1), d'où la proposition b.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `acidite-totale-d-un-vin__Q9__005`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des masses molaires (150,0/98,1), d'où la proposition b.
    → à la place, l'élève commet cette erreur : Choisit c (rapport inversé).

### Fiche `acidite-totale-d-un-vin__Q9__006`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__007`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__008`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__009`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__010`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__011`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__012`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__013`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des masses molaires (150,0/98,1), d'où la proposition b.
    → à la place, l'élève commet cette erreur : Choisit c (rapport inversé).
