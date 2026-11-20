# Lot 16 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_16.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Points de règlement au tennis de table
Contexte et données : Balle de 2,7 g, diamètre 40 mm ; g = 9,81 N/kg. Article 2.6.2 : la balle lancée verticalement doit s'élever d'au moins 16 cm. Article 2.1.3 : lâchée de 30 cm, la balle doit rebondir d'environ 23 cm. Balle ponctuelle M, frottements négligés, référentiel terrestre galiléen, axes Ox horizontal et Oy vertical vers le haut. Figure 2 : la chronophotographie du lancer montre un mouvement vertical vers le haut. Figure 3 : v(t) est une droite décroissante passant par A(0 ms ; 3,2 m/s) et B(300 ms ; 0,2 m/s). À t = 0, M est en O avec la vitesse v0. Programme python 1, ligne 6 : v_0 = np.sqrt(2*g*h_max) ; python 2, ligne 8 à compléter : v_ini = … (en km/h). Figure 6 (chute depuis 30 cm puis rebond à t = 0,24 s) : pendant la chute, les ronds (⚫) croissent depuis 0, les triangles (▲) décroissent et les carrés (■) restent constants. Après le rebond : t = 0,27 s : Ec = 5,4 mJ, Epp = 1,3 mJ ; t = 0,29 s : Ec = 4,5 mJ, Epp = 2,2 mJ ; t = 0,32 s : Ec = Epp = 3,4 mJ. Cinémomètre Doppler placé face au joueur : f0 = 24,125 GHz ; |Δf| = 2·f0·v/c ; mesure |Δf| = 4 470 Hz ; record du monde du smash : 112,5 km/h.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__000`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Confond ordre de grandeur et égalité.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__000`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__001`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__000`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(vx² + vy²) = vy.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__001`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement vertical : vx = 0.
    → à la place, l'élève commet cette erreur : Dit que vx est constante non nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(vx² + vy²) = vy.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__000`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dvy/dt = −g.
    → à la place, l'élève commet cette erreur : Signe de g faux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.
    → à la place, l'élève commet cette erreur : Oublie la constante.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__001`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale v(0) = v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__000`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__001`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.
    → à la place, l'élève commet cette erreur : Parle d'une fonction linéaire passant par l'origine.

### Fiche `points-de-reglement-au-tennis-de-table__Q5__000`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
    → à la place, l'élève commet cette erreur : Donne g négatif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g ≈ 10 m/s² (ms convertis).
    → à la place, l'élève commet cette erreur : Garde t en ms (g = 0,01).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__001`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g = −pente.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux points bien choisis sur la droite.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__000`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une origine pertinente (frottements, pointage, lecture).
    → à la place, l'élève commet cette erreur : Dit que g change avec la masse de la balle.

### Fiche `points-de-reglement-au-tennis-de-table__Q6__001`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q7__000`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dy/dt = v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale y(0) = 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q7__001`
Question Q7 (0,75 pt) : Montrer que y(t) = −½·g·t² + v0·t.
Corrigé (pour toi seulement) : dy/dt = −g·t + v0 ⇒ y = −½gt² + v0·t + C ; y(0) = 0 ⇒ C = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dy/dt = v(t).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation correcte (facteur ½).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale y(0) = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `points-de-reglement-au-tennis-de-table__Q8__000`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Prend y = 0 au sommet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hmax = v0²/(2g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `points-de-reglement-au-tennis-de-table__Q8__001`
Question Q8 (1 pt) : Justifier, avec y(t) et v(t), la formule v_0 = np.sqrt(2*g*h_max).
Corrigé (pour toi seulement) : Au sommet, v = 0 ⇒ tmax = v0/g ; hmax = y(tmax) = −½g(v0/g)² + v0²/g = v0²/(2g) ⇒ v0 = √(2g·hmax).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, v = 0 ⇒ tmax = v0/g.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hmax = v0²/(2g).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(2g·hmax).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien explicite avec la ligne 6 du programme (np.sqrt = racine carrée).

### Fiche `points-de-reglement-au-tennis-de-table__Q9__000`
Question Q9 (0,25 pt) : Indiquer la valeur de h_max à saisir pour la condition de l'article 2.6.2.
Corrigé (pour toi seulement) : h_max = 0.16 (m).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0,16 (en m).

### Fiche `points-de-reglement-au-tennis-de-table__Q9__001`
Question Q9 (0,25 pt) : Indiquer la valeur de h_max à saisir pour la condition de l'article 2.6.2.
Corrigé (pour toi seulement) : h_max = 0.16 (m).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 0,16 (en m).

---
## Exercice : Radar pédagogique équipé d'un panneau solaire
Contexte et données : Panneau photovoltaïque 850 mm × 950 mm, rendement annoncé 20 % ; Plum = E×S ; éclairement moyen E = 600 W/m². Figure 3 : sur la courbe P(U) à 600 W/m², le maximum vaut 100 W. Modèle de radar en classe : émetteur et récepteur d'ultrasons fixes, plaque sur un chariot à vitesse constante. Température 21,0 °C, donc v(son) = 344,25 m/s (tableau). Δf = 2·fE·vchariot/v. Chronophotographie (figure 7) : 13 intervalles entre t0 = 0 et t13 = 0,429 s ; positions x6 = 19,8 cm, x8 = 26,2 cm, x10 = 32,8 cm, x12 = 39,3 cm. Figure 8a (courbe A) : points à peu près constants autour de 0,096 m/s ; figure 8b (courbe B) : droite passant par l'origine et par le point (0,25 s ; 0,024 m). Figure 9 (chariot immobile) : 5 périodes du signal reçu entre 20 µs et 138 µs. Chariot en mouvement vers le radar : Δf = 22,7 Hz.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q1__000`
Question Q1 (0,5 pt) : Justifier, avec la figure 3, que la puissance électrique maximale vaut Pm = 100 W dans les conditions d'éclairement du radar.
Corrigé (pour toi seulement) : L'éclairement est de 600 W/m² ; sur la courbe P(U) correspondant à 600 W/m², le maximum vaut 100 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de la courbe à 600 W/m².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum de P lu à 100 W.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q1__001`
Question Q1 (0,5 pt) : Justifier, avec la figure 3, que la puissance électrique maximale vaut Pm = 100 W dans les conditions d'éclairement du radar.
Corrigé (pour toi seulement) : L'éclairement est de 600 W/m² ; sur la courbe P(U) correspondant à 600 W/m², le maximum vaut 100 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de la courbe à 600 W/m².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum de P lu à 100 W.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q2__000`
Question Q2 (0,75 pt) : Calculer le rendement η du panneau. Conclure.
Corrigé (pour toi seulement) : η = Pm/(E·S) = 100/(600×0,850×0,950) ≈ 0,206 = 20,6 % ≈ 20 % annoncé.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pm/(E·S).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 21 % (surface en m²).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conforme à la valeur annoncée.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q2__001`
Question Q2 (0,75 pt) : Calculer le rendement η du panneau. Conclure.
Corrigé (pour toi seulement) : η = Pm/(E·S) = 100/(600×0,850×0,950) ≈ 0,206 = 20,6 % ≈ 20 % annoncé.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pm/(E·S).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 21 % (surface en m²).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conforme à la valeur annoncée.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__000`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Décalage de fréquence dû au mouvement relatif.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens du décalage (rapprochement → fréquence plus élevée).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q3__001`
Question Q3 (0,5 pt) : Décrire qualitativement l'effet Doppler.
Corrigé (pour toi seulement) : Lorsque la source et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise : plus élevée au rapprochement, plus faible à l'éloignement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens du décalage (rapprochement → fréquence plus élevée).

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__000`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−2/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−2/0,066 ≈ 9,85×10^−2 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v7 ≈ 9,7×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Garde les positions en cm sans le dire.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q4__001`
Question Q4 (1 pt) : Calculer les vitesses v7 et v11 du chariot aux dates t7 et t11.
Corrigé (pour toi seulement) : τ = 0,429/13 s. v7 = (x8 − x6)/(2τ) = (26,2 − 19,8)×10^−2/(2×0,033) ≈ 9,70×10^−2 m/s ; v11 = (x12 − x10)/(2τ) = (39,3 − 32,8)×10^−2/0,066 ≈ 9,85×10^−2 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vitesse par les positions encadrantes : v7 = (x8 − x6)/(t8 − t6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de temps 2×0,429/13 ≈ 0,066 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v7 ≈ 9,7×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v11 ≈ 9,9×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q5__001`
Question Q5 (0,75 pt) : Associer, en justifiant, les courbes A et B aux grandeurs x(t) et vx(t).
Corrigé (pour toi seulement) : Courbe A (figure 8a) : valeurs constantes proches des vitesses calculées (≈ 0,097 m/s), donc vx. Courbe B (figure 8b) : grandeur croissante avec le temps, donc la position x.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = vx justifié (valeurs proches de Q4, constantes).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = x justifié (croissante).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification appuyée sur les valeurs des figures.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__000`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : coefficient directeur de x(t) ou moyenne de vx.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__001`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__000`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__001`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__000`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vchariot = Δf·v/(2fE).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 344,25 m/s à 21 °C.
    → à la place, l'élève commet cette erreur : Utilise c = 3,00×10^8 m/s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,3×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__001`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vchariot = Δf·v/(2fE).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,3×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

---
## Exercice : Satellites de communication
Contexte et données : Satellite de masse m sur orbite circulaire géostationnaire d'altitude h, soumis uniquement à la force gravitationnelle de la Terre (centre O, masse MT, rayon RT). Repère de Frenet (S, uN, uT). Document : les satellites géostationnaires survolent toujours la même zone (antenne fixe, large couverture, peu de satellites suffisent) ; les satellites LEO (400 à 1 000 km) ont un délai de transmission plus court mais il en faut des milliers (encombrement, pannes, débris, impact environnemental). Figure 1 : T² en fonction de r³ est une droite passant par l'origine, coefficient directeur k = 9,85×10^−14 s²·m^−3. Données : G = 6,67×10^−11 SI ; RT = 6,38×10^3 km ; période de rotation de la Terre TT = 23 h 56 min 4 s ; c = 3,00×10^8 m/s.

### Fiche `satellites-de-communication__Q1__000`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Référentiel géocentrique.
    → à la place, l'élève commet cette erreur : Répond « référentiel terrestre ».

### Fiche `satellites-de-communication__Q1__001`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q3__000`
Question Q3 (0,5 pt) : Donner l'expression vectorielle de FOS dans le repère de Frenet en fonction de G, m, MT, RT et h.
Corrigé (pour toi seulement) : FOS = G·m·MT/(RT + h)² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·m·MT/(RT + h)² (distance RT + h, au carré).
    → à la place, l'élève commet cette erreur : Distance non élevée au carré.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Direction et sens : +uN (vers le centre).

### Fiche `satellites-de-communication__Q4__001`
Question Q4 (1 pt) : En appliquant la deuxième loi de Newton, montrer que le mouvement circulaire de S est uniforme.
Corrigé (pour toi seulement) : Système {satellite}, référentiel géocentrique galiléen : m·a = FOS ⇒ a = G·MT/(RT+h)² · uN. Or dans Frenet a = (v²/(RT+h))·uN + (dv/dt)·uT. Par identification selon uT : dv/dt = 0 ⇒ v constante : mouvement uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen, 2e loi de Newton appliquée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = G·MT/(RT+h)² · uN.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de a dans Frenet : (v²/r)·uN + (dv/dt)·uT.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification selon uT : dv/dt = 0, donc v constante, mouvement uniforme.

### Fiche `satellites-de-communication__Q5__000`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée d'un tour complet autour de la Terre.
    → à la place, l'élève commet cette erreur : Confond avec la période de rotation du satellite sur lui-même.

### Fiche `satellites-de-communication__Q5__001`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.

### Fiche `satellites-de-communication__Q6__000`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h = (T²/k)^(1/3) − RT.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__001`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exploitation de la figure : T² = k·r³ (proportionnalité).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Prend T = 24 h exactement ou T = 365 jours.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
    → à la place, l'élève commet cette erreur : Garde T en heures.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h = (T²/k)^(1/3) − RT.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h ≈ 3,59×10^7 m ≈ 36 000 km.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `satellites-de-communication__Q7__001`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Écrit Δt = c/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt1 ≈ 0,12 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `satellites-de-communication__Q8__000`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
    → à la place, l'élève commet cette erreur : Inverse les avantages des deux types de satellites.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage LEO : délai faible (lien avec Q7).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : milliers de satellites nécessaires.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.
    → à la place, l'élève commet cette erreur : Oublie l'impact environnemental et les débris.

### Fiche `satellites-de-communication__Q8__001`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

---
## Exercice : Sécurité acoustique en atelier
Contexte et données : Protection individuelle obligatoire à partir de 85 dB ; niveau perçu après atténuation acceptable entre 65 et 80 dB. Échelle du document : autour de 85 dB → zone d'inconfort / risque (seuil de danger). L = 10·log(I/I0), I0 = 1,0×10^−12 W/m². Ouvrier sur machine d'intensité I1 = 3,0×10^−4 W/m² ; collègue à proximité : L2 = 80 dB. Figure 1 (atténuation selon le niveau reçu) : à 86 dB, casque et bouchons atténuent de la même façon ; à 110 dB, casque ≈ 36 dB d'atténuation, bouchons ≈ 26 dB. Machine d'usinage : L = 110 dB à d = 20 m ; L' = L − 10·log(d'/d).

### Fiche `securite-acoustique-2__Q1__000`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__001`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L1 ≈ 85 dB avec unité.
    → à la place, l'élève commet cette erreur : Utilise ln au lieu de log (≈ 196 dB).

### Fiche `securite-acoustique-2__Q2__000`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__001`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconfort / seuil de risque, cohérent avec L1.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `securite-acoustique-2__Q3__000`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = I0·10^(L2/10).
    → à la place, l'élève commet cette erreur : I2 = I0·10^L2 (oubli du /10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 86 dB.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
