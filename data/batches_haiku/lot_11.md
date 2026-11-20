# Lot 11 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_11.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `le-kefir-de-fruit__Q8__001`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode pertinente (pression ou volume de CO2, masse…).

### Fiche `le-kefir-de-fruit__Q9__000`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
    → à la place, l'élève commet cette erreur : Recopie la relation sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : néth = Céth·VBoisson.

### Fiche `le-kefir-de-fruit__Q9__001`
Question Q9 (0,75 pt) : Montrer que nglu(t) = nglu(t0) − Céth(t)·VBoisson/2.
Corrigé (pour toi seulement) : nglu(t) = nglu(t0) − nglu consommé ; 1 glucose donne 2 éthanol : nglu consommé = néth/2 = Céth·V/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Restant = initial − consommé.
    → à la place, l'élève commet cette erreur : Recopie la relation sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie : consommé = néth/2.
    → à la place, l'élève commet cette erreur : Écrit consommé = 2·néth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : néth = Céth·VBoisson.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

---
## Exercice : Le Mölkky
Contexte et données : Bâton de masse m lancé, soumis uniquement à son poids, référentiel terrestre galiléen. Repère : Ox horizontal, Oy vertical vers le haut ; à t = 0, G est en (0 ; h), vitesse initiale v0 faisant l'angle α avec l'horizontale. Données : v0 = 4,9 m/s ; h = 0,70 m ; α = 30° ; g = 9,8 m/s². Le joueur a 41 points et doit atteindre exactement 50 ; quille 9 (9 points) à xq9 = 3,0 m, quille 1 à 4,0 m, quille 5 à 5,0 m ; quilles assimilées à des points au sol ; pas de rebond. Programme Python (figure 3) : ligne 18 Ec = 0.5*0.4*(vx[i]**2 + vy[i]**2) ; ligne 20 Ep = 0.4*9.81*y[i] ; ligne 22 « Em = » à compléter. Figure 4 : courbe A croissante au début du vol puis décroissante, courbe B décroissante au début puis croissante, courbe C constante ; la courbe de Ep s'annule à t ≈ 0,7 s.

### Fiche `le-molkky__Q1__000`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = g (poids seul).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `le-molkky__Q1__001`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `le-molkky__Q2__000`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.

### Fiche `le-molkky__Q2__001`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination des constantes par les conditions initiales.

### Fiche `le-molkky__Q3__000`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx et vy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équations horaires finales correctes.

### Fiche `le-molkky__Q3__001`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx et vy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, y(0) = h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équations horaires finales correctes.

### Fiche `le-molkky__Q4__000`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q4__001`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q5__000`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Vise la quille 5 ou additionne plusieurs quilles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : la quille 9 tombe, partie gagnée.

### Fiche `le-molkky__Q5__001`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il faut renverser la quille 9 seule (41 + 9 = 50).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(3,0) ≈ 0 m (≈ 1 cm).
    → à la place, l'élève commet cette erreur : Erreur de calcul : oublie le carré de 3,0.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : la quille 9 tombe, partie gagnée.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-molkky__Q6__000`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,4 kg.

### Fiche `le-molkky__Q6__001`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,4 kg.

### Fiche `le-molkky__Q7__000`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep (ou Ecl[i] + Epl[i]).

### Fiche `le-molkky__Q7__001`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `le-molkky__Q8__000`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = Em constante (conservation, poids seul).

### Fiche `le-molkky__Q8__001`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Ep (altitude qui augmente au début).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = Ec (vitesse qui diminue au début).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = Em constante (conservation, poids seul).

### Fiche `le-molkky__Q9__000`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.

### Fiche `le-molkky__Q9__001`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de vol ≈ 0,7 s (Ep = 0).
    → à la place, l'élève commet cette erreur : Prend la date du sommet de la trajectoire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Utilise sin au lieu de cos dans x(t).

---
## Exercice : Le réfrigérateur
Contexte et données : Partie 1 : bouteille d'eau S, VS = 1,5 L, ρS = 1,00 kg/L, cS = 4,18×10^3 J·K^−1·kg^−1, θidéale = 16 °C. Loi de Newton : Φ = α·(θréfri − θ(t)) reçu par S, α = 0,50 W/K. Modèle : θ(t) = A·e^(−t/τ) + B. Lectures sur la figure 1 : θ(0) ≈ 20,5 °C, asymptote ≈ 7,0 °C, la tangente à l'origine coupe l'asymptote à t ≈ 12×10^3 s. Équation différentielle : dθ/dt + θ/τ = θréfri/τ, avec τ = ρS·VS·cS/α. Solution : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec θ0 = 20,4 °C et θréfri = 6,8 °C. Partie 2 : air assimilé à un gaz parfait, PV = nRT, R = 8,314 J·K^−1·mol^−1, Vréfri = 0,15 m³, Tamb = 293 K, Pamb = 1 009,1×10^2 Pa, g = 9,8 N/kg ; porte fermée : système fermé ; température stabilisée à 277 K ; pression réellement mesurée à 277 K ≈ 1 009,1×10^2 Pa. Figure 2 : 3 s après la fermeture, Pintérieure ≈ 1 008,55×10^2 Pa. Porte assimilée à une plaque de surface 1,2 m².

### Fiche `le-refrigerateur__Q10__000`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__001`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q11__000`
Question Q11 (0,5 pt) : À l'aide de la figure 2, justifier qu'il peut être difficile de rouvrir la porte 3 s après sa fermeture.
Corrigé (pour toi seulement) : Pintérieure ≈ 1 008,55×10^2 Pa < Pamb : l'air extérieur pousse plus fort sur la porte que l'air intérieur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pintérieure ≈ 1 008,55×10^2 Pa à t1 + 3 s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pintérieure < Pextérieure : force pressante extérieure plus grande.

### Fiche `le-refrigerateur__Q11__001`
Question Q11 (0,5 pt) : À l'aide de la figure 2, justifier qu'il peut être difficile de rouvrir la porte 3 s après sa fermeture.
Corrigé (pour toi seulement) : Pintérieure ≈ 1 008,55×10^2 Pa < Pamb : l'air extérieur pousse plus fort sur la porte que l'air intérieur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pintérieure ≈ 1 008,55×10^2 Pa à t1 + 3 s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pintérieure < Pextérieure : force pressante extérieure plus grande.

### Fiche `le-refrigerateur__Q12__000`
Question Q12 (0,5 pt) : Déterminer la valeur et la direction de la résultante des forces pressantes sur la porte (S = 1,2 m²) à Δt = 3 s. Commenter.
Corrigé (pour toi seulement) : F = (Pamb − Pint)·S = (1 009,1 − 1 008,55)×10^2×1,2 ≈ 66 N, perpendiculaire à la porte, dirigée vers l'intérieur du réfrigérateur. Équivaut au poids d'environ 6,7 kg : ouverture difficile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : F = ΔP·S ≈ 66 N.
    → à la place, l'élève commet cette erreur : Calcule Pamb·S ≈ 1,2×10^5 N.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Direction (perpendiculaire, vers l'intérieur) et commentaire.
    → à la place, l'élève commet cette erreur : Oublie la direction.

### Fiche `le-refrigerateur__Q12__001`
Question Q12 (0,5 pt) : Déterminer la valeur et la direction de la résultante des forces pressantes sur la porte (S = 1,2 m²) à Δt = 3 s. Commenter.
Corrigé (pour toi seulement) : F = (Pamb − Pint)·S = (1 009,1 − 1 008,55)×10^2×1,2 ≈ 66 N, perpendiculaire à la porte, dirigée vers l'intérieur du réfrigérateur. Équivaut au poids d'environ 6,7 kg : ouverture difficile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : F = ΔP·S ≈ 66 N.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Direction (perpendiculaire, vers l'intérieur) et commentaire.

### Fiche `le-refrigerateur__Q1__000`
Question Q1 (0,25 pt) : Caractériser qualitativement le phénomène de convection.
Corrigé (pour toi seulement) : Transfert thermique par déplacement de matière, dans les fluides (liquides et gaz).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert avec mouvement de matière, dans un fluide.

### Fiche `le-refrigerateur__Q1__001`
Question Q1 (0,25 pt) : Caractériser qualitativement le phénomène de convection.
Corrigé (pour toi seulement) : Transfert thermique par déplacement de matière, dans les fluides (liquides et gaz).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert avec mouvement de matière, dans un fluide.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `le-refrigerateur__Q2__001`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Aucune justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).

### Fiche `le-refrigerateur__Q3__001`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
    → à la place, l'élève commet cette erreur : Écrit θ(0) = A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q5__000`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-refrigerateur__Q5__001`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-refrigerateur__Q6__000`
Question Q6 (0,5 pt) : Établir l'expression de tidéale en fonction de τ, θ0, θréfri et θidéale.
Corrigé (pour toi seulement) : θidéale − θréfri = (θ0 − θréfri)·e^(−t/τ) ⇒ tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler l'exponentielle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)).

### Fiche `le-refrigerateur__Q6__001`
Question Q6 (0,5 pt) : Établir l'expression de tidéale en fonction de τ, θ0, θréfri et θidéale.
Corrigé (pour toi seulement) : θidéale − θréfri = (θ0 − θréfri)·e^(−t/τ) ⇒ tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler l'exponentielle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)).

### Fiche `le-refrigerateur__Q7__000`
Question Q7 (0,5 pt) : Calculer tidéale (θidéale = 16 °C) et indiquer si c'est cohérent avec le graphique.
Corrigé (pour toi seulement) : tidéale = −12×10^3×ln((16 − 6,8)/(20,4 − 6,8)) ≈ 4,7×10^3 s. Sur le graphique, θ = 16 °C vers 4,7×10^3 s : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tidéale ≈ 4,7×10^3 s.
    → à la place, l'élève commet cette erreur : Utilise τ = 12 s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérification sur le graphique : cohérent.

### Fiche `le-refrigerateur__Q7__001`
Question Q7 (0,5 pt) : Calculer tidéale (θidéale = 16 °C) et indiquer si c'est cohérent avec le graphique.
Corrigé (pour toi seulement) : tidéale = −12×10^3×ln((16 − 6,8)/(20,4 − 6,8)) ≈ 4,7×10^3 s. Sur le graphique, θ = 16 °C vers 4,7×10^3 s : cohérent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tidéale ≈ 4,7×10^3 s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérification sur le graphique : cohérent.
    → à la place, l'élève commet cette erreur : Pas de vérification graphique.

### Fiche `le-refrigerateur__Q8__000`
Question Q8 (0,5 pt) : Expliquer pourquoi P/T peut être considéré constant lors du refroidissement (système fermé).
Corrigé (pour toi seulement) : P/T = n·R/Vréfri ; système fermé ⇒ n constant ; volume constant ⇒ P/T constant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P/T = n·R/V.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n et V constants (système fermé, volume fixe).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `le-refrigerateur__Q8__001`
Question Q8 (0,5 pt) : Expliquer pourquoi P/T peut être considéré constant lors du refroidissement (système fermé).
Corrigé (pour toi seulement) : P/T = n·R/Vréfri ; système fermé ⇒ n constant ; volume constant ⇒ P/T constant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P/T = n·R/V.
    → à la place, l'élève commet cette erreur : Écrit P/T = n·V/R.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n et V constants (système fermé, volume fixe).
    → à la place, l'élève commet cette erreur : Justifie par « la température est constante ».

### Fiche `le-refrigerateur__Q9__001`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf = P0·Tf/T0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf ≈ 9,54×10^4 Pa.

---
## Exercice : Le satellite TESS
Contexte et données : Système TOI 270 : étoile E et exoplanètes 1 et 2 en orbites circulaires uniformes. G = 6,67×10^−11 SI ; petits angles : sin α ≈ tan α ≈ α. Données : R1 = 6,77×10^6 km ; R2 = 1,08×10^7 km ; T2 = 11,4 jours ; rE = 2,63×10^5 km ; ME = 7,68×10^29 kg. Référentiel centré sur E, galiléen ; repère de Frenet (P, uT, uN), uN dirigé vers E. Transit de l'exoplanète 1 : ΔPlum = (r1/rE)² ; lecture sur la figure 3 : ΔPlum ≈ 0,004 ; le transit (angle α balayé) dure environ 0,8 h ; figure 2 : sin α = (r1 + rE)/R1.

### Fiche `le-satellite-tess__Q1__001`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·M2·ME/R2².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-satellite-tess__Q2__000`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélération normale v²/R2 dans le repère de Frenet.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = √(G·ME/R2).
    → à la place, l'élève commet cette erreur : v2 = √(G·ME/R2²).

### Fiche `le-satellite-tess__Q2__001`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton appliquée (système, référentiel).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q3__000`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de v2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q3__001`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de v2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q4__000`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ME ≈ 7,7×10^29 kg, comparée au tableau.

### Fiche `le-satellite-tess__Q4__001`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R2 en m et T2 en s.
    → à la place, l'élève commet cette erreur : Garde R2 en km.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-satellite-tess__Q5__000`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__001`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = T2·(R1/R2)^(3/2).
    → à la place, l'élève commet cette erreur : Rapport des rayons inversé (T1 ≈ 23 jours).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5,7 jours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-satellite-tess__Q6__000`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Appui sur la relation (r1 au numérateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Conclut que ΔPlum diminue.
