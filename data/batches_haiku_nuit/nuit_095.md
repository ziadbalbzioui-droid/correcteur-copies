# Lot 095 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_095.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le gallate de propyle
Contexte et données : Synthèse du gallate de propyle (E310) à partir d'acide gallique et de propan-1-ol, en présence d'ions H+ (indiqués au-dessus de la flèche). Le groupe carboxyle de l'acide gallique devient un groupe ester. Mécanisme en 5 étapes : l'espèce A, formée à l'étape 4, est consommée à une étape suivante. Teneur maximale autorisée : 200 mg par kg d'aliment. M(acide gallique) = 170,1 g/mol ; M(gallate de propyle) = 212,2 g/mol ; ρ(huile d'olive) = 0,91 kg/L ; propan-1-ol en excès ; rendement 60 % ; stœchiométrie 1:1.

### Fiche `le-gallate-de-propyle__Q6__016`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(gallate) ≈ 0,43 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du rendement : division par 0,60.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(acide gallique) ≈ 120 g, avec un commentaire.

### Fiche `le-gallate-de-propyle__Q6__017`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du rendement : division par 0,60.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(acide gallique) ≈ 120 g, avec un commentaire.

---
## Exercice : Le kéfir de fruit
Contexte et données : Titrage conductimétrique de V1 = 250,0 mL d'eau du robinet par le nitrate d'argent C = 1,00×10^−2 mol/L : Ag+ + Cl− → AgCl(s). M(Cl) = 35,5 g/mol ; λ(Cl−) = 7,6 ; λ(NO3−) = 7,1 ; λ(Ag+) = 6,2 mS·m²/mol. Programme Python : ligne 4 « V1 = … » (volume titré en mL), ligne 5 « C = … » (mol/L), ligne 7 « VE = … », lignes 11 et 13 déjà écrites sur le modèle [valeur pour V = 0, V = VE, V = Vmax] ; ligne 15 « nproduit = [ … ] » (AgCl formé), volumes en mL convertis par 0.001. Figure 2 : σ diminue légèrement puis augmente ; les deux droites se coupent à VE = 10,8 mL. Teneur maximale en chlorure pour la fermentation : 2 g/L. Fermentation : C6H12O6 → 2 CH3CH2OH + 2 CO2(g) ; M(glucose) = 180,0 g/mol ; VBoisson = 1 L ; 20 g de glucose introduits ; suivi de la concentration en éthanol. Figure 3 : ln Cglu en fonction de t, droite d'équation ln Cglu = −5,34×10^−6·t − 2,22 ; t1/2 = ln2/k. Recette : fermenter au moins 24 h. IR : O–H 3 200–3 700 cm^−1 (forte, large) ; C=O 1 650–1 730 (forte, fine) ; C=C 1 620–1 680. Spectre B : bande forte et large vers 3 200–3 400 cm^−1 ; spectre A : pas de bande O–H. Seul l'acide citrique possède des liaisons O–H (le citral est un aldéhyde). Solubilités : limonène et citral très peu solubles dans l'eau, convenables dans l'acétate d'éthyle, grandes dans le cyclohexane ; acide citrique grande dans l'eau et dans l'acétate d'éthyle, nulle dans le cyclohexane. Miscibilité avec l'eau : acétate d'éthyle faible, cyclohexane nulle. CCM : l'extrait K donne une seule tache, à la même hauteur que l'acide citrique A.

### Fiche `le-kefir-de-fruit__Q10__002`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = −dCglu/dt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : v = k·Cglu².

### Fiche `le-kefir-de-fruit__Q10__003`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = −dCglu/dt.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre 1 : v = k·Cglu, d'où l'équation.

### Fiche `le-kefir-de-fruit__Q10__004`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = −dCglu/dt.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : v = k·Cglu².

### Fiche `le-kefir-de-fruit__Q10__005`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = −dCglu/dt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre 1 : v = k·Cglu, d'où l'équation.

### Fiche `le-kefir-de-fruit__Q10__006`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = −dCglu/dt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-kefir-de-fruit__Q10__007`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = −dCglu/dt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre 1 : v = k·Cglu, d'où l'équation.

### Fiche `le-kefir-de-fruit__Q10__008`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = −dCglu/dt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : v = k·Cglu².

### Fiche `le-kefir-de-fruit__Q10__009`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = −dCglu/dt.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-kefir-de-fruit__Q10__010`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = −dCglu/dt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `le-kefir-de-fruit__Q10__011`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = −dCglu/dt.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : v = k·Cglu².

### Fiche `le-kefir-de-fruit__Q10__012`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = −dCglu/dt.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : v = k·Cglu².

### Fiche `le-kefir-de-fruit__Q10__013`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = −dCglu/dt.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : v = k·Cglu².

### Fiche `le-kefir-de-fruit__Q10__014`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = −dCglu/dt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : v = k·Cglu².

### Fiche `le-kefir-de-fruit__Q10__015`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = −dCglu/dt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre 1 : v = k·Cglu, d'où l'équation.

### Fiche `le-kefir-de-fruit__Q10__016`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = −dCglu/dt.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre 1 : v = k·Cglu, d'où l'équation.

### Fiche `le-kefir-de-fruit__Q10__017`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = −dCglu/dt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre 1 : v = k·Cglu, d'où l'équation.

### Fiche `le-kefir-de-fruit__Q11__002`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme nulle vérifiée.

### Fiche `le-kefir-de-fruit__Q11__003`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme nulle vérifiée.

### Fiche `le-kefir-de-fruit__Q11__004`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme nulle vérifiée.

### Fiche `le-kefir-de-fruit__Q11__005`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −k.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `le-kefir-de-fruit__Q11__006`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −k.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `le-kefir-de-fruit__Q11__007`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −k.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `le-kefir-de-fruit__Q11__008`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.

### Fiche `le-kefir-de-fruit__Q11__009`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `le-kefir-de-fruit__Q11__010`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.

### Fiche `le-kefir-de-fruit__Q11__011`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −k.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-kefir-de-fruit__Q11__012`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `le-kefir-de-fruit__Q11__013`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −k.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme nulle vérifiée.

### Fiche `le-kefir-de-fruit__Q11__014`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme nulle vérifiée.

### Fiche `le-kefir-de-fruit__Q11__015`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme nulle vérifiée.

### Fiche `le-kefir-de-fruit__Q11__016`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `le-kefir-de-fruit__Q11__017`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −k.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-kefir-de-fruit__Q12__002`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ln Cglu = ln Cglu(0) − k·t.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La figure montre une droite.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `le-kefir-de-fruit__Q12__003`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Écrit ln(a·e^b) = ln a × b.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La figure montre une droite.
    → à la place, l'élève commet cette erreur : Parle de proportionnalité.

### Fiche `le-kefir-de-fruit__Q12__004`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ln Cglu = ln Cglu(0) − k·t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__005`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__006`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__007`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Écrit ln(a·e^b) = ln a × b.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__008`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Écrit ln(a·e^b) = ln a × b.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La figure montre une droite.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `le-kefir-de-fruit__Q12__009`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ln Cglu = ln Cglu(0) − k·t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__010`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ln Cglu = ln Cglu(0) − k·t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__011`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Écrit ln(a·e^b) = ln a × b.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La figure montre une droite.
    → à la place, l'élève commet cette erreur : Parle de proportionnalité.

### Fiche `le-kefir-de-fruit__Q12__012`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__013`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__014`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Écrit ln(a·e^b) = ln a × b.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La figure montre une droite.
    → à la place, l'élève commet cette erreur : Parle de proportionnalité.

### Fiche `le-kefir-de-fruit__Q12__015`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ln Cglu = ln Cglu(0) − k·t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__016`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__017`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.
