# Lot 044 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_044.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Étude d'un vernis à ongles
Contexte et données : Synthèse de l'éthanoate d'éthyle CH3COOC2H5 (acide éthanoïque + éthanol, acide sulfurique, chauffage à reflux). Étape 1 du mécanisme : flèche courbe d'un doublet non liant d'un oxygène vers H+. Protocole : V1 = 11,7 mL d'éthanol, V2 = 14,3 mL d'acide éthanoïque, 5 gouttes d'acide sulfurique, reflux 15 min (étape 1) ; ampoule à décanter avec 50 mL d'eau salée, élimination de la phase aqueuse (étape 2) ; lavage par l'hydrogénocarbonate de sodium, séchage, filtration (étape 3). Données (M en g/mol ; ρ en g/mL ; solubilité dans l'eau salée) : acide éthanoïque 60,0 ; 1,05 ; très grande — éthanol 46,1 ; 0,789 ; très grande — éthanoate d'éthyle 88,1 ; 0,902 ; presque nulle — acide sulfurique 98,0 ; très grande — eau salée ρ = 1,15. Couples CO2,H2O/HCO3− et CH3COOH/CH3COO−. Volume d'ester obtenu : 12,0 mL ; acide éthanoïque en excès. Propositions : A, éthanol en excès ; B, doubler l'acide sulfurique ; C, éliminer l'eau formée. Dosage du pigment Fe2O3 (optimum à 5 % en masse) : solution mère C0 = 3,58×10^−4 mol/L d'ions Fe2+ ; étalons de 50,0 mL avec Vi = 2,0 à 12,0 mL (S5 : 10,0 mL). Spectre d'absorption : maximum vers 510 nm. Courbe d'étalonnage A = f(C) : droite passant par l'origine ; A = 0,360 correspond à C = 32 µmol/L. Échantillon : m = 0,0103 g de vernis dans 50,0 mL ; Fe2O3 + 6H3O+ → 2Fe3+ + 9H2O ; chaque Fe3+ devient un Fe2+ ; As = 0,360 ; M(Fe2O3) = 159,7 g/mol.

### Fiche `etude-d-un-vernis-a-ongles__Q9__010`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__011`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C5 = C0·V0/V5.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__012`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C5 = C0·V0/V5.
    → à la place, l'élève commet cette erreur : C5 = C0·V5/V0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,16×10^−5 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `etude-d-un-vernis-a-ongles__Q9__013`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__014`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C5 = C0·V0/V5.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__015`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__016`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__017`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

---
## Exercice : Étude d'une lessive multi-usages
Contexte et données : Lessive au carbonate de sodium (annoncé entre 30 et 60 % en masse). M(Na2CO3) = 106,0 g/mol ; pKA1(CO2,aq/HCO3−) = 6,4 ; pKA2(HCO3−/CO3^2−) = 10,3. Figure 1 (diagramme de distribution) : courbe 1 majoritaire à pH faible, courbe 2 au milieu, courbe 3 à pH élevé ; les courbes 2 et 3 se croisent à 50 % pour pH = 10,3. Protocole : 4,0 g de lessive dissous dans une fiole de 100,0 mL, solution diluée 10 fois, 50,0 mL titrés par HCl à cA = 1,0×10^−1 mol/L. Figure 2 : première équivalence à Véq1 = 7,5 mL (extremum de la dérivée), seconde à Véq2 = 16,9 mL. Pour du carbonate de sodium pur, Véq2 = 2·Véq1.

### Fiche `etude-d-une-lessive-multi-usages__Q1__002`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__003`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 6,4 et 10,3 avec l'ordre correct.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `etude-d-une-lessive-multi-usages__Q1__004`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 6,4 et 10,3 avec l'ordre correct.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `etude-d-une-lessive-multi-usages__Q1__005`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__006`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 6,4 et 10,3 avec l'ordre correct.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `etude-d-une-lessive-multi-usages__Q1__007`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__008`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__009`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__010`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__011`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__012`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 6,4 et 10,3 avec l'ordre correct.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `etude-d-une-lessive-multi-usages__Q1__013`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__014`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__015`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 6,4 et 10,3 avec l'ordre correct.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `etude-d-une-lessive-multi-usages__Q1__016`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 6,4 et 10,3 avec l'ordre correct.

### Fiche `etude-d-une-lessive-multi-usages__Q1__017`
Question Q1 (0,25 pt) : Représenter le diagramme de prédominance des espèces associées à CO2(aq).
Corrigé (pour toi seulement) : pH < 6,4 : CO2(aq) ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 6,4 et 10,3 avec l'ordre correct.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `etude-d-une-lessive-multi-usages__Q2__002`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbes 1 et 3 attribuées avec justification par le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__003`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbes 1 et 3 attribuées avec justification par le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__004`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbes 1 et 3 attribuées avec justification par le pH.
    → à la place, l'élève commet cette erreur : Inverse les courbes 1 et 3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__005`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbes 1 et 3 attribuées avec justification par le pH.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = HCO3−.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `etude-d-une-lessive-multi-usages__Q2__006`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbes 1 et 3 attribuées avec justification par le pH.
    → à la place, l'élève commet cette erreur : Inverse les courbes 1 et 3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__007`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbes 1 et 3 attribuées avec justification par le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__008`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbes 1 et 3 attribuées avec justification par le pH.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__009`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbes 1 et 3 attribuées avec justification par le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__010`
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

### Fiche `etude-d-une-lessive-multi-usages__Q2__011`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbes 1 et 3 attribuées avec justification par le pH.
    → à la place, l'élève commet cette erreur : Inverse les courbes 1 et 3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = HCO3−.
    → à la place, l'élève commet cette erreur : Associe sans justifier.

### Fiche `etude-d-une-lessive-multi-usages__Q2__012`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbes 1 et 3 attribuées avec justification par le pH.
    → à la place, l'élève commet cette erreur : Inverse les courbes 1 et 3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = HCO3−.
    → à la place, l'élève commet cette erreur : Associe sans justifier.

### Fiche `etude-d-une-lessive-multi-usages__Q2__013`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbes 1 et 3 attribuées avec justification par le pH.
    → à la place, l'élève commet cette erreur : Inverse les courbes 1 et 3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__014`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbes 1 et 3 attribuées avec justification par le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__015`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbes 1 et 3 attribuées avec justification par le pH.
    → à la place, l'élève commet cette erreur : Inverse les courbes 1 et 3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__016`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbes 1 et 3 attribuées avec justification par le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q2__017`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbes 1 et 3 attribuées avec justification par le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q3__002`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 2 et 3 à pH = 10,3.

### Fiche `etude-d-une-lessive-multi-usages__Q3__003`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 1 et 2.

### Fiche `etude-d-une-lessive-multi-usages__Q3__004`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 1 et 2.

### Fiche `etude-d-une-lessive-multi-usages__Q3__005`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 2 et 3 à pH = 10,3.

### Fiche `etude-d-une-lessive-multi-usages__Q3__006`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 1 et 2.

### Fiche `etude-d-une-lessive-multi-usages__Q3__007`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.

### Fiche `etude-d-une-lessive-multi-usages__Q3__008`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 2 et 3 à pH = 10,3.

### Fiche `etude-d-une-lessive-multi-usages__Q3__009`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 1 et 2.

### Fiche `etude-d-une-lessive-multi-usages__Q3__010`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 2 et 3 à pH = 10,3.

### Fiche `etude-d-une-lessive-multi-usages__Q3__011`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 2 et 3 à pH = 10,3.
