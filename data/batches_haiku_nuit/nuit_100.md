# Lot 100 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_100.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le Mölkky
Contexte et données : Bâton de masse m lancé, soumis uniquement à son poids, référentiel terrestre galiléen. Repère : Ox horizontal, Oy vertical vers le haut ; à t = 0, G est en (0 ; h), vitesse initiale v0 faisant l'angle α avec l'horizontale. Données : v0 = 4,9 m/s ; h = 0,70 m ; α = 30° ; g = 9,8 m/s². Le joueur a 41 points et doit atteindre exactement 50 ; quille 9 (9 points) à xq9 = 3,0 m, quille 1 à 4,0 m, quille 5 à 5,0 m ; quilles assimilées à des points au sol ; pas de rebond. Programme Python (figure 3) : ligne 18 Ec = 0.5*0.4*(vx[i]**2 + vy[i]**2) ; ligne 20 Ep = 0.4*9.81*y[i] ; ligne 22 « Em = » à compléter. Figure 4 : courbe A croissante au début du vol puis décroissante, courbe B décroissante au début puis croissante, courbe C constante ; la courbe de Ep s'annule à t ≈ 0,7 s.

### Fiche `le-molkky__Q1__010`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `le-molkky__Q1__011`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `le-molkky__Q1__012`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = g (poids seul).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `le-molkky__Q1__013`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
    → à la place, l'élève commet cette erreur : Énonce le principe d'inertie à la place.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = g (poids seul).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `le-molkky__Q1__014`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = g (poids seul).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `le-molkky__Q1__015`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = g (poids seul).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-molkky__Q1__016`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = g (poids seul).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-molkky__Q1__017`
Question Q1 (0,75 pt) : Énoncer la deuxième loi de Newton et l'utiliser pour établir ax(t) et ay(t).
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme des forces extérieures est égale à m·a. Système {bâton}, poids seul : m·g = m·a ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énoncé de la 2e loi de Newton (référentiel galiléen, ΣF = m·a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = g (poids seul).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `le-molkky__Q2__002`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination des constantes par les conditions initiales.

### Fiche `le-molkky__Q2__003`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.

### Fiche `le-molkky__Q2__004`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.

### Fiche `le-molkky__Q2__005`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `le-molkky__Q2__006`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.

### Fiche `le-molkky__Q2__007`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.

### Fiche `le-molkky__Q2__008`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.

### Fiche `le-molkky__Q2__009`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.

### Fiche `le-molkky__Q2__010`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination des constantes par les conditions initiales.

### Fiche `le-molkky__Q2__011`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination des constantes par les conditions initiales.

### Fiche `le-molkky__Q2__012`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination des constantes par les conditions initiales.

### Fiche `le-molkky__Q2__013`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination des constantes par les conditions initiales.

### Fiche `le-molkky__Q2__014`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination des constantes par les conditions initiales.

### Fiche `le-molkky__Q2__015`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.

### Fiche `le-molkky__Q2__016`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination des constantes par les conditions initiales.

### Fiche `le-molkky__Q2__017`
Question Q2 (0,75 pt) : Établir vx(t) et vy(t).
Corrigé (pour toi seulement) : Primitives : vx = C1, vy = −g·t + C2. Conditions initiales : v0x = v0·cos α, v0y = v0·sin α ⇒ vx = v0·cos α ; vy = −g·t + v0·sin α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination des constantes par les conditions initiales.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `le-molkky__Q3__002`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx et vy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équations horaires finales correctes.

### Fiche `le-molkky__Q3__003`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx et vy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-molkky__Q3__004`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.
    → à la place, l'élève commet cette erreur : Oublie le ½ devant g·t².

### Fiche `le-molkky__Q3__005`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, y(0) = h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.
    → à la place, l'élève commet cette erreur : Oublie le ½ devant g·t².

### Fiche `le-molkky__Q3__006`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.
    → à la place, l'élève commet cette erreur : Oublie le ½ devant g·t².

### Fiche `le-molkky__Q3__007`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.
    → à la place, l'élève commet cette erreur : Oublie le ½ devant g·t².

### Fiche `le-molkky__Q3__008`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.

### Fiche `le-molkky__Q3__009`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.
    → à la place, l'élève commet cette erreur : Oublie le ½ devant g·t².

### Fiche `le-molkky__Q3__010`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équations horaires finales correctes.

### Fiche `le-molkky__Q3__011`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `le-molkky__Q3__012`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équations horaires finales correctes.

### Fiche `le-molkky__Q3__013`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx et vy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équations horaires finales correctes.

### Fiche `le-molkky__Q3__014`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx et vy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, y(0) = h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équations horaires finales correctes.

### Fiche `le-molkky__Q3__015`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx et vy.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équations horaires finales correctes.

### Fiche `le-molkky__Q3__016`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx et vy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.
    → à la place, l'élève commet cette erreur : Oublie le ½ devant g·t².

### Fiche `le-molkky__Q3__017`
Question Q3 (0,75 pt) : Établir x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives de v : x = v0·cos α·t + C3 ; y = −½gt² + v0·sin α·t + C4. À t = 0 : x = 0, y = h ⇒ C3 = 0, C4 = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx et vy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équations horaires finales correctes.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-molkky__Q4__002`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination de t et expression littérale de y(x).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q4__003`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination de t et expression littérale de y(x).
    → à la place, l'élève commet cette erreur : Oublie le carré de cos α.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficients −0,27 et 0,58 retrouvés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians (coefficients faux).

### Fiche `le-molkky__Q4__004`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination de t et expression littérale de y(x).
    → à la place, l'élève commet cette erreur : Oublie le carré de cos α.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficients −0,27 et 0,58 retrouvés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians (coefficients faux).

### Fiche `le-molkky__Q4__005`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination de t et expression littérale de y(x).
    → à la place, l'élève commet cette erreur : Oublie le carré de cos α.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficients −0,27 et 0,58 retrouvés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians (coefficients faux).

### Fiche `le-molkky__Q4__006`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q4__007`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q4__008`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q4__009`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination de t et expression littérale de y(x).
    → à la place, l'élève commet cette erreur : Oublie le carré de cos α.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q4__010`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficients −0,27 et 0,58 retrouvés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians (coefficients faux).

### Fiche `le-molkky__Q4__011`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination de t et expression littérale de y(x).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.
