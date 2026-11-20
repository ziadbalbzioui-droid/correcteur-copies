# Lot 055 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_055.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__016`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A : H2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__017`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A : H2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__002`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Équation non simplifiée (H+ et e− restants).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__003`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des volumes 2:1 conforme.
    → à la place, l'élève commet cette erreur : Associe 4,0 mL à O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__004`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Équation non simplifiée (H+ et e− restants).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des volumes 2:1 conforme.
    → à la place, l'élève commet cette erreur : Associe 4,0 mL à O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__005`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Équation non simplifiée (H+ et e− restants).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des volumes 2:1 conforme.
    → à la place, l'élève commet cette erreur : Associe 4,0 mL à O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__006`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__007`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__008`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__009`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__010`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Équation non simplifiée (H+ et e− restants).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des volumes 2:1 conforme.
    → à la place, l'élève commet cette erreur : Associe 4,0 mL à O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__011`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Équation non simplifiée (H+ et e− restants).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__012`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__013`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des volumes 2:1 conforme.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__014`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Équation non simplifiée (H+ et e− restants).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des volumes 2:1 conforme.
    → à la place, l'élève commet cette erreur : Associe 4,0 mL à O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__015`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__016`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des volumes 2:1 conforme.
    → à la place, l'élève commet cette erreur : Associe 4,0 mL à O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q14__017`
Question Q14 (0,5 pt) : Écrire l'équation de l'électrolyse et valider la stœchiométrie avec les volumes de gaz (4,0 et 2,0 mL).
Corrigé (pour toi seulement) : 2H2O → 2H2 + O2 ; volume de H2 (4,0 mL) double de celui de O2 (2,0 mL), conforme aux coefficients 2:1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport des volumes 2:1 conforme.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__002`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 32 C (Δt = 200 s).
    → à la place, l'élève commet cette erreur : Δt = 3,20 min.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__003`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne ≈ 3,3×10^−4 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__004`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne ≈ 3,3×10^−4 mol.
    → à la place, l'élève commet cette erreur : Multiplie par NA·e.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__005`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__006`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__007`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 32 C (Δt = 200 s).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__008`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__009`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__010`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__011`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 32 C (Δt = 200 s).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne ≈ 3,3×10^−4 mol.
    → à la place, l'élève commet cette erreur : Multiplie par NA·e.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__012`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__013`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne ≈ 3,3×10^−4 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__014`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 32 C (Δt = 200 s).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne ≈ 3,3×10^−4 mol.
    → à la place, l'élève commet cette erreur : Multiplie par NA·e.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__015`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__016`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q15__017`
Question Q15 (0,5 pt) : Calculer la quantité d'électricité Q et en déduire la quantité de matière d'électrons échangés.
Corrigé (pour toi seulement) : Q = 0,16×200 = 32 C ; ne = Q/(NA·e) = 32/(6,02×10^23×1,6×10^−19) ≈ 3,3×10^−4 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 32 C (Δt = 200 s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne ≈ 3,3×10^−4 mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__002`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = ne/2.
    → à la place, l'élève commet cette erreur : n(H2) = ne (8,0 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__003`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__004`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = ne/2.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V ≈ 4,0 mL, comparé à l'expérience.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__005`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = ne/2.
    → à la place, l'élève commet cette erreur : n(H2) = ne (8,0 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__006`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = ne/2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__007`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V ≈ 4,0 mL, comparé à l'expérience.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__008`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__009`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V ≈ 4,0 mL, comparé à l'expérience.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__010`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V ≈ 4,0 mL, comparé à l'expérience.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__011`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__012`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__013`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__014`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V ≈ 4,0 mL, comparé à l'expérience.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__015`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = ne/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V ≈ 4,0 mL, comparé à l'expérience.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__016`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = ne/2.
    → à la place, l'élève commet cette erreur : n(H2) = ne (8,0 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V ≈ 4,0 mL, comparé à l'expérience.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q16__017`
Question Q16 (0,5 pt) : En déduire le volume de dihydrogène attendu et le comparer à l'expérience.
Corrigé (pour toi seulement) : n(H2) = ne/2 ≈ 1,66×10^−4 mol ; V = n·Vm ≈ 4,0×10^−3 L = 4,0 mL : conforme aux 4,0 mL mesurés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V ≈ 4,0 mL, comparé à l'expérience.
