# Lot 041 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_041.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `etude-d-un-vernis-a-ongles__Q13__004`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__005`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pourcentage ≈ 1,2 %.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par 100.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__006`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__007`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__008`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__009`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pourcentage ≈ 1,2 %.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par 100.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : < 5 % : non optimal.
    → à la place, l'élève commet cette erreur : Conclut optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__010`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pourcentage ≈ 1,2 %.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par 100.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__011`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__012`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pourcentage ≈ 1,2 %.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par 100.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__013`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pourcentage ≈ 1,2 %.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par 100.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : < 5 % : non optimal.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `etude-d-un-vernis-a-ongles__Q13__014`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pourcentage ≈ 1,2 %.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par 100.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : < 5 % : non optimal.
    → à la place, l'élève commet cette erreur : Conclut optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__015`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__016`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : < 5 % : non optimal.
    → à la place, l'élève commet cette erreur : Conclut optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q13__017`
Question Q13 (0,5 pt) : En déduire si le vernis a un pouvoir couvrant optimal (5 % en masse).
Corrigé (pour toi seulement) : m(Fe2O3) = 0,80×10^−6×159,7 ≈ 1,3×10^−4 g ; pourcentage = 1,3×10^−4/0,0103 ≈ 1,2 % < 5 % : non optimal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pourcentage ≈ 1,2 %.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : < 5 % : non optimal.

### Fiche `etude-d-un-vernis-a-ongles__Q1__002`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formule semi-développée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__003`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formule semi-développée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__004`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
    → à la place, l'élève commet cette erreur : Inverse les chaînes : CH3CH2–CO–O–CH3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester identifié.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__005`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des esters.
    → à la place, l'élève commet cette erreur : Famille des acides carboxyliques.

### Fiche `etude-d-un-vernis-a-ongles__Q1__006`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__007`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__008`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formule semi-développée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__009`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
    → à la place, l'élève commet cette erreur : Inverse les chaînes : CH3CH2–CO–O–CH3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des esters.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `etude-d-un-vernis-a-ongles__Q1__010`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formule semi-développée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester identifié.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__011`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formule semi-développée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester identifié.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__012`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
    → à la place, l'élève commet cette erreur : Inverse les chaînes : CH3CH2–CO–O–CH3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester identifié.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des esters.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `etude-d-un-vernis-a-ongles__Q1__013`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
    → à la place, l'élève commet cette erreur : Inverse les chaînes : CH3CH2–CO–O–CH3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester identifié.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des esters.
    → à la place, l'élève commet cette erreur : Famille des acides carboxyliques.

### Fiche `etude-d-un-vernis-a-ongles__Q1__014`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__015`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester identifié.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des esters.
    → à la place, l'élève commet cette erreur : Famille des acides carboxyliques.

### Fiche `etude-d-un-vernis-a-ongles__Q1__016`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formule semi-développée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q1__017`
Question Q1 (0,75 pt) : Écrire la formule semi-développée de l'éthanoate d'éthyle, identifier son groupe caractéristique et nommer la famille.
Corrigé (pour toi seulement) : CH3–CO–O–CH2–CH3 (CH3COOCH2CH3) ; groupe ester –COO– ; famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formule semi-développée correcte.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester identifié.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des esters.

### Fiche `etude-d-un-vernis-a-ongles__Q2__002`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__003`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__004`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O.
    → à la place, l'élève commet cette erreur : Dit que la flèche va de H+ vers O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__005`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O.
    → à la place, l'élève commet cette erreur : Dit que la flèche va de H+ vers O.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune électronique).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `etude-d-un-vernis-a-ongles__Q2__006`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O.
    → à la place, l'élève commet cette erreur : Dit que la flèche va de H+ vers O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__007`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O.
    → à la place, l'élève commet cette erreur : Dit que la flèche va de H+ vers O.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune électronique).
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `etude-d-un-vernis-a-ongles__Q2__008`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune électronique).
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `etude-d-un-vernis-a-ongles__Q2__009`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune électronique).
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `etude-d-un-vernis-a-ongles__Q2__010`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune électronique).
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `etude-d-un-vernis-a-ongles__Q2__011`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__012`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__013`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O.
    → à la place, l'élève commet cette erreur : Dit que la flèche va de H+ vers O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__014`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__015`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__016`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q2__017`
Question Q2 (0,5 pt) : Justifier le sens de la flèche courbe de la première étape du mécanisme.
Corrigé (pour toi seulement) : La flèche part du site donneur riche en électrons (doublet non liant de l'oxygène) vers le site accepteur pauvre en électrons (H+, lacune).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site accepteur : H+ (lacune électronique).

### Fiche `etude-d-un-vernis-a-ongles__Q3__002`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (accélère, régénéré).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absent de l'équation-bilan.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `etude-d-un-vernis-a-ongles__Q3__003`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absent de l'équation-bilan.

### Fiche `etude-d-un-vernis-a-ongles__Q3__004`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absent de l'équation-bilan.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-un-vernis-a-ongles__Q3__005`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (accélère, régénéré).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absent de l'équation-bilan.
