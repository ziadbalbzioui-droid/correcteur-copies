# Lot 023 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_023.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Contrôle d'un médicament (ibuprofène)
Contexte et données : Boîte d'ibuprofène étiquetée 200 mg. L'ibuprofène possède un groupe carboxyle (acide carboxylique), noté R–COOH. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; C=O acide carboxylique 1 680–1 710 cm^−1 (forte). Le spectre de l'échantillon montre une bande large autour de 3 000 cm^−1 et une bande forte et fine vers 1 700 cm^−1. Protocole : l'ibuprofène d'un comprimé est mis dans une fiole de 100 mL ; on en prélève 20 mL, on ajoute 50 mL d'eau et 5 gouttes de rouge de crésol ; titrage par la soude Cb = 2,5×10^−2 mol/L. M(ibuprofène) = 206,28 g/mol ; pKA = 4,91 ; pH à l'équivalence ≈ 8,1 ; zone de virage du rouge de crésol : 7,2–8,8 ; virage à Vb,eq = 15,5 mL. L'ibuprofène est commercialisé en 100, 200 ou 400 mg.

### Fiche `controle-d-un-medicament__Q6__016`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur différente selon le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le virage repère l'équivalence.

### Fiche `controle-d-un-medicament__Q6__017`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le virage repère l'équivalence.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `controle-d-un-medicament__Q7__002`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq dans la zone de virage.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur adapté (avec éventuelle nuance).
    → à la place, l'élève commet cette erreur : Conclut inadapté car 8,1 ≠ 7.

### Fiche `controle-d-un-medicament__Q7__003`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq dans la zone de virage.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__004`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq dans la zone de virage.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__005`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq dans la zone de virage.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__006`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq dans la zone de virage.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__007`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq dans la zone de virage.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__008`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq dans la zone de virage.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__009`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq dans la zone de virage.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__010`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq dans la zone de virage.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur adapté (avec éventuelle nuance).
    → à la place, l'élève commet cette erreur : Conclut inadapté car 8,1 ≠ 7.

### Fiche `controle-d-un-medicament__Q7__011`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq dans la zone de virage.
    → à la place, l'élève commet cette erreur : Compare la zone de virage au pKA (4,91).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__012`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq dans la zone de virage.
    → à la place, l'élève commet cette erreur : Compare la zone de virage au pKA (4,91).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur adapté (avec éventuelle nuance).
    → à la place, l'élève commet cette erreur : Conclut inadapté car 8,1 ≠ 7.

### Fiche `controle-d-un-medicament__Q7__013`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq dans la zone de virage.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur adapté (avec éventuelle nuance).
    → à la place, l'élève commet cette erreur : Conclut inadapté car 8,1 ≠ 7.

### Fiche `controle-d-un-medicament__Q7__014`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq dans la zone de virage.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__015`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq dans la zone de virage.
    → à la place, l'élève commet cette erreur : Compare la zone de virage au pKA (4,91).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q7__016`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq dans la zone de virage.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur adapté (avec éventuelle nuance).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `controle-d-un-medicament__Q7__017`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq dans la zone de virage.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q8__002`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,9×10^−4 mol dans 20 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 400 mg.

### Fiche `controle-d-un-medicament__Q8__003`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,9×10^−4 mol dans 20 mL.
    → à la place, l'élève commet cette erreur : Garde Vb,eq en mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 400 mg.

### Fiche `controle-d-un-medicament__Q8__004`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,9×10^−4 mol dans 20 mL.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 5 (20 mL prélevés sur 100 mL).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `controle-d-un-medicament__Q8__005`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,9×10^−4 mol dans 20 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 400 mg.

### Fiche `controle-d-un-medicament__Q8__006`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,9×10^−4 mol dans 20 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 5 (20 mL prélevés sur 100 mL).
    → à la place, l'élève commet cette erreur : Oublie le facteur 5 (m ≈ 80 mg).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `controle-d-un-medicament__Q8__007`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,9×10^−4 mol dans 20 mL.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 5 (20 mL prélevés sur 100 mL).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `controle-d-un-medicament__Q8__008`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,9×10^−4 mol dans 20 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `controle-d-un-medicament__Q8__009`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,9×10^−4 mol dans 20 mL.
    → à la place, l'élève commet cette erreur : Garde Vb,eq en mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `controle-d-un-medicament__Q8__010`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,9×10^−4 mol dans 20 mL.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `controle-d-un-medicament__Q8__011`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,9×10^−4 mol dans 20 mL.
    → à la place, l'élève commet cette erreur : Garde Vb,eq en mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 5 (20 mL prélevés sur 100 mL).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `controle-d-un-medicament__Q8__012`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,9×10^−4 mol dans 20 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `controle-d-un-medicament__Q8__013`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,9×10^−4 mol dans 20 mL.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 5 (20 mL prélevés sur 100 mL).
    → à la place, l'élève commet cette erreur : Utilise un facteur 70/20 en comptant les 50 mL d'eau ajoutés.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `controle-d-un-medicament__Q8__014`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,9×10^−4 mol dans 20 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 400 mg.

### Fiche `controle-d-un-medicament__Q8__015`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,9×10^−4 mol dans 20 mL.
    → à la place, l'élève commet cette erreur : Garde Vb,eq en mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 400 mg.

### Fiche `controle-d-un-medicament__Q8__016`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,9×10^−4 mol dans 20 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 400 mg.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `controle-d-un-medicament__Q8__017`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,9×10^−4 mol dans 20 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 5 (20 mL prélevés sur 100 mL).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 400 mg.

### Fiche `controle-d-un-medicament__Q9__002`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Différent des 200 mg annoncés : erreur d'étiquetage.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `controle-d-un-medicament__Q9__003`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 400 mg correspond à une forme commercialisée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

### Fiche `controle-d-un-medicament__Q9__004`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les formes commercialisées.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Différent des 200 mg annoncés : erreur d'étiquetage.
    → à la place, l'élève commet cette erreur : Conclut à un défaut de fabrication.

### Fiche `controle-d-un-medicament__Q9__005`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 400 mg correspond à une forme commercialisée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

### Fiche `controle-d-un-medicament__Q9__006`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 400 mg correspond à une forme commercialisée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Différent des 200 mg annoncés : erreur d'étiquetage.
    → à la place, l'élève commet cette erreur : Conclut à un défaut de fabrication.

### Fiche `controle-d-un-medicament__Q9__007`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les formes commercialisées.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Différent des 200 mg annoncés : erreur d'étiquetage.
    → à la place, l'élève commet cette erreur : Conclut à un défaut de fabrication.

### Fiche `controle-d-un-medicament__Q9__008`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Différent des 200 mg annoncés : erreur d'étiquetage.
    → à la place, l'élève commet cette erreur : Conclut à un défaut de fabrication.

### Fiche `controle-d-un-medicament__Q9__009`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 400 mg correspond à une forme commercialisée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

### Fiche `controle-d-un-medicament__Q9__010`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les formes commercialisées.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

### Fiche `controle-d-un-medicament__Q9__011`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 400 mg correspond à une forme commercialisée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

### Fiche `controle-d-un-medicament__Q9__012`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

### Fiche `controle-d-un-medicament__Q9__013`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 400 mg correspond à une forme commercialisée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

### Fiche `controle-d-un-medicament__Q9__014`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les formes commercialisées.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Différent des 200 mg annoncés : erreur d'étiquetage.
    → à la place, l'élève commet cette erreur : Conclut à un défaut de fabrication.

### Fiche `controle-d-un-medicament__Q9__015`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les formes commercialisées.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

### Fiche `controle-d-un-medicament__Q9__016`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Différent des 200 mg annoncés : erreur d'étiquetage.
    → à la place, l'élève commet cette erreur : Conclut à un défaut de fabrication.

### Fiche `controle-d-un-medicament__Q9__017`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 400 mg correspond à une forme commercialisée.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.
