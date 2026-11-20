# Lot 098 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_098.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le kéfir de fruit
Contexte et données : Titrage conductimétrique de V1 = 250,0 mL d'eau du robinet par le nitrate d'argent C = 1,00×10^−2 mol/L : Ag+ + Cl− → AgCl(s). M(Cl) = 35,5 g/mol ; λ(Cl−) = 7,6 ; λ(NO3−) = 7,1 ; λ(Ag+) = 6,2 mS·m²/mol. Programme Python : ligne 4 « V1 = … » (volume titré en mL), ligne 5 « C = … » (mol/L), ligne 7 « VE = … », lignes 11 et 13 déjà écrites sur le modèle [valeur pour V = 0, V = VE, V = Vmax] ; ligne 15 « nproduit = [ … ] » (AgCl formé), volumes en mL convertis par 0.001. Figure 2 : σ diminue légèrement puis augmente ; les deux droites se coupent à VE = 10,8 mL. Teneur maximale en chlorure pour la fermentation : 2 g/L. Fermentation : C6H12O6 → 2 CH3CH2OH + 2 CO2(g) ; M(glucose) = 180,0 g/mol ; VBoisson = 1 L ; 20 g de glucose introduits ; suivi de la concentration en éthanol. Figure 3 : ln Cglu en fonction de t, droite d'équation ln Cglu = −5,34×10^−6·t − 2,22 ; t1/2 = ln2/k. Recette : fermenter au moins 24 h. IR : O–H 3 200–3 700 cm^−1 (forte, large) ; C=O 1 650–1 730 (forte, fine) ; C=C 1 620–1 680. Spectre B : bande forte et large vers 3 200–3 400 cm^−1 ; spectre A : pas de bande O–H. Seul l'acide citrique possède des liaisons O–H (le citral est un aldéhyde). Solubilités : limonène et citral très peu solubles dans l'eau, convenables dans l'acétate d'éthyle, grandes dans le cyclohexane ; acide citrique grande dans l'eau et dans l'acétate d'éthyle, nulle dans le cyclohexane. Miscibilité avec l'eau : acétate d'éthyle faible, cyclohexane nulle. CCM : l'extrait K donne une seule tache, à la même hauteur que l'acide citrique A.

### Fiche `le-kefir-de-fruit__Q3__006`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__007`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__008`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence C·VE = C1·V1.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__009`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence C·VE = C1·V1.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__010`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__011`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__012`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__013`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence C·VE = C1·V1.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = C1*V1/C.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-kefir-de-fruit__Q3__014`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__015`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__016`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__017`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q4__002`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 0 au départ, C·VE ensuite (constant après l'équivalence).
    → à la place, l'élève commet cette erreur : Écrit C*Vmax pour V = Vmax.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion mL → L (×0.001).
    → à la place, l'élève commet cette erreur : Oublie la conversion des mL.

### Fiche `le-kefir-de-fruit__Q4__003`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__004`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 0 au départ, C·VE ensuite (constant après l'équivalence).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__005`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 0 au départ, C·VE ensuite (constant après l'équivalence).
    → à la place, l'élève commet cette erreur : Écrit C*Vmax pour V = Vmax.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion mL → L (×0.001).
    → à la place, l'élève commet cette erreur : Oublie la conversion des mL.

### Fiche `le-kefir-de-fruit__Q4__006`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 0 au départ, C·VE ensuite (constant après l'équivalence).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion mL → L (×0.001).
    → à la place, l'élève commet cette erreur : Oublie la conversion des mL.

### Fiche `le-kefir-de-fruit__Q4__007`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__008`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__009`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion mL → L (×0.001).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `le-kefir-de-fruit__Q4__010`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion mL → L (×0.001).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `le-kefir-de-fruit__Q4__011`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 0 au départ, C·VE ensuite (constant après l'équivalence).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__012`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__013`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__014`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__015`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__016`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 0 au départ, C·VE ensuite (constant après l'équivalence).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__017`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0 au départ, C·VE ensuite (constant après l'équivalence).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q6__002`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.

### Fiche `le-kefir-de-fruit__Q6__003`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ(NO3−) < λ(Cl−), donc diminution.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car « les ions disparaissent ».
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-kefir-de-fruit__Q6__004`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `le-kefir-de-fruit__Q6__005`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `le-kefir-de-fruit__Q6__006`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Remplacement de Cl− par NO3−.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `le-kefir-de-fruit__Q6__007`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.

### Fiche `le-kefir-de-fruit__Q6__008`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.

### Fiche `le-kefir-de-fruit__Q6__009`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Remplacement de Cl− par NO3−.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `le-kefir-de-fruit__Q6__010`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Remplacement de Cl− par NO3−.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ(NO3−) < λ(Cl−), donc diminution.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car « les ions disparaissent ».
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-kefir-de-fruit__Q6__011`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Remplacement de Cl− par NO3−.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.

### Fiche `le-kefir-de-fruit__Q6__012`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.

### Fiche `le-kefir-de-fruit__Q6__013`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ(NO3−) < λ(Cl−), donc diminution.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car « les ions disparaissent ».
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `le-kefir-de-fruit__Q6__014`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ(NO3−) < λ(Cl−), donc diminution.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car « les ions disparaissent ».
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.

### Fiche `le-kefir-de-fruit__Q6__015`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Remplacement de Cl− par NO3−.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ(NO3−) < λ(Cl−), donc diminution.
    → à la place, l'élève commet cette erreur : Dit que σ diminue car « les ions disparaissent ».
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `le-kefir-de-fruit__Q6__016`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Remplacement de Cl− par NO3−.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.
    → à la place, l'élève commet cette erreur : Oublie la phase après l'équivalence.

### Fiche `le-kefir-de-fruit__Q6__017`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Remplacement de Cl− par NO3−.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.

### Fiche `le-kefir-de-fruit__Q7__002`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 10,8 mL (intersection des droites).
    → à la place, l'élève commet cette erreur : Lit le minimum de σ de façon imprécise (ou 15 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm = C·VE·M(Cl)/V1.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__003`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−2 g/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__004`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.
    → à la place, l'élève commet cette erreur : Pas de conclusion.

### Fiche `le-kefir-de-fruit__Q7__005`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm = C·VE·M(Cl)/V1.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__006`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q7__007`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−2 g/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.
    → à la place, l'élève commet cette erreur : Pas de conclusion.
