# Lot 097 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_097.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `le-kefir-de-fruit__Q16__004`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Ignore le critère de miscibilité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__005`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__006`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Ignore le critère de miscibilité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__007`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__008`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Ignore le critère de miscibilité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__009`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__010`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Ignore le critère de miscibilité.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acétate d'éthyle.
    → à la place, l'élève commet cette erreur : Choisit le cyclohexane (non miscible) sans voir l'acide citrique.

### Fiche `le-kefir-de-fruit__Q16__011`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__012`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acétate d'éthyle.
    → à la place, l'élève commet cette erreur : Choisit le cyclohexane (non miscible) sans voir l'acide citrique.

### Fiche `le-kefir-de-fruit__Q16__013`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Ignore le critère de miscibilité.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acétate d'éthyle.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-kefir-de-fruit__Q16__014`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Ignore le critère de miscibilité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__015`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__016`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Ignore le critère de miscibilité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__017`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q17__002`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même hauteur de migration que A : acide citrique.

### Fiche `le-kefir-de-fruit__Q17__003`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même hauteur de migration que A : acide citrique.

### Fiche `le-kefir-de-fruit__Q17__004`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `le-kefir-de-fruit__Q17__005`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même hauteur de migration que A : acide citrique.

### Fiche `le-kefir-de-fruit__Q17__006`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Répond citral.

### Fiche `le-kefir-de-fruit__Q17__007`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Répond citral.

### Fiche `le-kefir-de-fruit__Q17__008`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même hauteur de migration que A : acide citrique.

### Fiche `le-kefir-de-fruit__Q17__009`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `le-kefir-de-fruit__Q17__010`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Répond citral.

### Fiche `le-kefir-de-fruit__Q17__011`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `le-kefir-de-fruit__Q17__012`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `le-kefir-de-fruit__Q17__013`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Répond citral.

### Fiche `le-kefir-de-fruit__Q17__014`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Répond citral.

### Fiche `le-kefir-de-fruit__Q17__015`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Répond citral.

### Fiche `le-kefir-de-fruit__Q17__016`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même hauteur de migration que A : acide citrique.

### Fiche `le-kefir-de-fruit__Q17__017`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : Répond citral.

### Fiche `le-kefir-de-fruit__Q2__002`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q2__003`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V1 = 250.0.
    → à la place, l'élève commet cette erreur : V1 = 0.25 alors que le programme travaille en mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).
    → à la place, l'élève commet cette erreur : C = 1E2.

### Fiche `le-kefir-de-fruit__Q2__004`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q2__005`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V1 = 250.0.
    → à la place, l'élève commet cette erreur : V1 = 0.25 alors que le programme travaille en mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `le-kefir-de-fruit__Q2__006`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V1 = 250.0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q2__007`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V1 = 250.0.
    → à la place, l'élève commet cette erreur : V1 = 0.25 alors que le programme travaille en mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).
    → à la place, l'élève commet cette erreur : C = 1E2.

### Fiche `le-kefir-de-fruit__Q2__008`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V1 = 250.0.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `le-kefir-de-fruit__Q2__009`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).
    → à la place, l'élève commet cette erreur : C = 1E2.

### Fiche `le-kefir-de-fruit__Q2__010`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `le-kefir-de-fruit__Q2__011`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q2__012`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q2__013`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q2__014`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).
    → à la place, l'élève commet cette erreur : C = 1E2.

### Fiche `le-kefir-de-fruit__Q2__015`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q2__016`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q2__017`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q3__002`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__003`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = C1*V1/C.
    → à la place, l'élève commet cette erreur : VE = C*V1/C1.

### Fiche `le-kefir-de-fruit__Q3__004`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence C·VE = C1·V1.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__005`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE = C1*V1/C.
    → à la place, l'élève commet cette erreur : VE = C*V1/C1.
