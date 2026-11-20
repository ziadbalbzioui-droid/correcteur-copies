# Lot 096 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_096.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `le-kefir-de-fruit__Q13__002`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__003`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__004`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 19,5 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__005`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent avec les 20 g.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-kefir-de-fruit__Q13__006`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 19,5 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__007`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 19,5 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__008`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent avec les 20 g.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-kefir-de-fruit__Q13__009`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
    → à la place, l'élève commet cette erreur : Prend Cglu(0) = −2,22.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 19,5 g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent avec les 20 g.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-kefir-de-fruit__Q13__010`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__011`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 19,5 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__012`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent avec les 20 g.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-kefir-de-fruit__Q13__013`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
    → à la place, l'élève commet cette erreur : Prend Cglu(0) = −2,22.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 19,5 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__014`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 19,5 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__015`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent avec les 20 g.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-kefir-de-fruit__Q13__016`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent avec les 20 g.

### Fiche `le-kefir-de-fruit__Q13__017`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 19,5 g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent avec les 20 g.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-kefir-de-fruit__Q14__002`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__003`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = 5,34×10^−6 s^−1 (opposé de la pente).
    → à la place, l'élève commet cette erreur : Prend k = −5,34×10^−6 (négatif).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
    → à la place, l'élève commet cette erreur : Oublie la conversion en heures pour comparer à 24 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente avec les 24 h de la recette.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-kefir-de-fruit__Q14__004`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
    → à la place, l'élève commet cette erreur : Oublie la conversion en heures pour comparer à 24 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__005`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = 5,34×10^−6 s^−1 (opposé de la pente).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__006`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
    → à la place, l'élève commet cette erreur : Oublie la conversion en heures pour comparer à 24 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente avec les 24 h de la recette.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-kefir-de-fruit__Q14__007`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__008`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__009`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__010`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
    → à la place, l'élève commet cette erreur : Oublie la conversion en heures pour comparer à 24 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__011`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = 5,34×10^−6 s^−1 (opposé de la pente).
    → à la place, l'élève commet cette erreur : Prend k = −5,34×10^−6 (négatif).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__012`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente avec les 24 h de la recette.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-kefir-de-fruit__Q14__013`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente avec les 24 h de la recette.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-kefir-de-fruit__Q14__014`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__015`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
    → à la place, l'élève commet cette erreur : Oublie la conversion en heures pour comparer à 24 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente avec les 24 h de la recette.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-kefir-de-fruit__Q14__016`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q14__017`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente avec les 24 h de la recette.

### Fiche `le-kefir-de-fruit__Q15__002`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H large sur le spectre B.
    → à la place, l'élève commet cette erreur : Justifie par la bande C=O, commune aux deux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = acide citrique, A = citral.

### Fiche `le-kefir-de-fruit__Q15__003`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = acide citrique, A = citral.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-kefir-de-fruit__Q15__004`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = acide citrique, A = citral.
    → à la place, l'élève commet cette erreur : Inverse les deux spectres.

### Fiche `le-kefir-de-fruit__Q15__005`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H large sur le spectre B.
    → à la place, l'élève commet cette erreur : Justifie par la bande C=O, commune aux deux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = acide citrique, A = citral.

### Fiche `le-kefir-de-fruit__Q15__006`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = acide citrique, A = citral.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-kefir-de-fruit__Q15__007`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H large sur le spectre B.
    → à la place, l'élève commet cette erreur : Justifie par la bande C=O, commune aux deux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = acide citrique, A = citral.

### Fiche `le-kefir-de-fruit__Q15__008`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H large sur le spectre B.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = acide citrique, A = citral.
    → à la place, l'élève commet cette erreur : Inverse les deux spectres.

### Fiche `le-kefir-de-fruit__Q15__009`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H large sur le spectre B.
    → à la place, l'élève commet cette erreur : Justifie par la bande C=O, commune aux deux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = acide citrique, A = citral.
    → à la place, l'élève commet cette erreur : Inverse les deux spectres.

### Fiche `le-kefir-de-fruit__Q15__010`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H large sur le spectre B.
    → à la place, l'élève commet cette erreur : Justifie par la bande C=O, commune aux deux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = acide citrique, A = citral.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-kefir-de-fruit__Q15__011`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H large sur le spectre B.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = acide citrique, A = citral.
    → à la place, l'élève commet cette erreur : Inverse les deux spectres.

### Fiche `le-kefir-de-fruit__Q15__012`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = acide citrique, A = citral.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-kefir-de-fruit__Q15__013`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = acide citrique, A = citral.

### Fiche `le-kefir-de-fruit__Q15__014`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = acide citrique, A = citral.

### Fiche `le-kefir-de-fruit__Q15__015`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = acide citrique, A = citral.

### Fiche `le-kefir-de-fruit__Q15__016`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = acide citrique, A = citral.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-kefir-de-fruit__Q15__017`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = acide citrique, A = citral.

### Fiche `le-kefir-de-fruit__Q16__002`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__003`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acétate d'éthyle.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
