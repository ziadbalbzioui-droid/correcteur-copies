# Lot 006 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_006.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `acidite-totale-d-un-vin__Q9__014`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des masses molaires (150,0/98,1), d'où la proposition b.
    → à la place, l'élève commet cette erreur : Choisit a sans justification.

### Fiche `acidite-totale-d-un-vin__Q9__015`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__016`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

### Fiche `acidite-totale-d-un-vin__Q9__017`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des masses molaires (150,0/98,1), d'où la proposition b.

---
## Exercice : Analyse d'un comprimé d'aspirine
Contexte et données : Comprimé d'aspirine 500 mg saisi par les douanes. L'aspirine contient un groupe carboxyle (COOH) et un groupe ester (COO–C) sur un cycle benzénique. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; O–H alcool 3 200–3 400 ; C=O ester 1 700–1 740 ; C=O acide 1 680–1 710 (fines). Le spectre de l'échantillon présente une bande large entre 2 500 et 3 200 cm^−1 et des bandes fortes et fines vers 1 700 cm^−1. Solution S : comprimé dissous dans V = 500,0 mL ; Va = 20,0 mL titrés par la soude Cb = 1,00×10^−2 mol/L, préparée à partir de C0 = 5,00×10^−2 mol/L. Verrerie : fioles jaugées 50,0 / 100,0 / 200,0 mL ; pipettes jaugées 1,0 / 2,0 / 10,0 / 25,0 mL. Courbe pH-métrique : la méthode des tangentes donne VE ≈ 8,8 mL. Tolérance de la pharmacopée : ±15 % de la masse affichée ; M(aspirine) = 180,2 g/mol.

### Fiche `analyse-d-un-comprime__Q1__002`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `analyse-d-un-comprime__Q1__003`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Confond groupe caractéristique et famille (« groupe acide carboxylique »).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `analyse-d-un-comprime__Q1__004`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `analyse-d-un-comprime__Q1__005`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme le groupe ester « cétone » ou « éther ».

### Fiche `analyse-d-un-comprime__Q1__006`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `analyse-d-un-comprime__Q1__007`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme le groupe ester « cétone » ou « éther ».

### Fiche `analyse-d-un-comprime__Q1__008`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `analyse-d-un-comprime__Q1__009`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `analyse-d-un-comprime__Q1__010`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `analyse-d-un-comprime__Q1__011`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `analyse-d-un-comprime__Q1__012`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Confond groupe caractéristique et famille (« groupe acide carboxylique »).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme le groupe ester « cétone » ou « éther ».

### Fiche `analyse-d-un-comprime__Q1__013`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `analyse-d-un-comprime__Q1__014`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Confond groupe caractéristique et famille (« groupe acide carboxylique »).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `analyse-d-un-comprime__Q1__015`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Confond groupe caractéristique et famille (« groupe acide carboxylique »).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme le groupe ester « cétone » ou « éther ».

### Fiche `analyse-d-un-comprime__Q1__016`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme le groupe ester « cétone » ou « éther ».

### Fiche `analyse-d-un-comprime__Q1__017`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `analyse-d-un-comprime__Q2__002`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `analyse-d-un-comprime__Q2__003`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.

### Fiche `analyse-d-un-comprime__Q2__004`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.
    → à la place, l'élève commet cette erreur : Ne relie pas les bandes aux groupes de la molécule.

### Fiche `analyse-d-un-comprime__Q2__005`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.

### Fiche `analyse-d-un-comprime__Q2__006`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.

### Fiche `analyse-d-un-comprime__Q2__007`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.
    → à la place, l'élève commet cette erreur : Ne relie pas les bandes aux groupes de la molécule.

### Fiche `analyse-d-un-comprime__Q2__008`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `analyse-d-un-comprime__Q2__009`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.

### Fiche `analyse-d-un-comprime__Q2__010`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.

### Fiche `analyse-d-un-comprime__Q2__011`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.

### Fiche `analyse-d-un-comprime__Q2__012`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Attribue la bande large à un O–H d'alcool.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.
    → à la place, l'élève commet cette erreur : Ne relie pas les bandes aux groupes de la molécule.

### Fiche `analyse-d-un-comprime__Q2__013`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.

### Fiche `analyse-d-un-comprime__Q2__014`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.
    → à la place, l'élève commet cette erreur : Ne relie pas les bandes aux groupes de la molécule.

### Fiche `analyse-d-un-comprime__Q2__015`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Attribue la bande large à un O–H d'alcool.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.

### Fiche `analyse-d-un-comprime__Q2__016`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `analyse-d-un-comprime__Q2__017`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.
    → à la place, l'élève commet cette erreur : Ne relie pas les bandes aux groupes de la molécule.

### Fiche `analyse-d-un-comprime__Q3__002`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q3__003`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q3__004`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q3__005`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette de 10,0 mL et fiole de 50,0 mL.
    → à la place, l'élève commet cette erreur : Pipette de 2,0 mL et fiole de 100,0 mL (facteur 50).

### Fiche `analyse-d-un-comprime__Q3__006`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
    → à la place, l'élève commet cette erreur : Facteur inversé (0,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette de 10,0 mL et fiole de 50,0 mL.
    → à la place, l'élève commet cette erreur : Pipette de 2,0 mL et fiole de 100,0 mL (facteur 50).

### Fiche `analyse-d-un-comprime__Q3__007`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q3__008`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q3__009`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
    → à la place, l'élève commet cette erreur : Facteur inversé (0,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette de 10,0 mL et fiole de 50,0 mL.
    → à la place, l'élève commet cette erreur : Pipette de 2,0 mL et fiole de 100,0 mL (facteur 50).

### Fiche `analyse-d-un-comprime__Q3__010`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
    → à la place, l'élève commet cette erreur : Facteur inversé (0,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette de 10,0 mL et fiole de 50,0 mL.
    → à la place, l'élève commet cette erreur : Pipette de 2,0 mL et fiole de 100,0 mL (facteur 50).

### Fiche `analyse-d-un-comprime__Q3__011`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q3__012`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette de 10,0 mL et fiole de 50,0 mL.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `analyse-d-un-comprime__Q3__013`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q3__014`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q3__015`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
    → à la place, l'élève commet cette erreur : Facteur inversé (0,2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.
