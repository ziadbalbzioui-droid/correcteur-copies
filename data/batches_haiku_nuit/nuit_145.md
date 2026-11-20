# Lot 145 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_145.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `points-de-reglement-au-tennis-de-table__Q3__004`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale v(0) = v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__005`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__006`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale v(0) = v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__007`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__008`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale v(0) = v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__009`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.
    → à la place, l'élève commet cette erreur : Oublie la constante.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__010`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dvy/dt = −g.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.
    → à la place, l'élève commet cette erreur : Oublie la constante.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__011`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.
    → à la place, l'élève commet cette erreur : Oublie la constante.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__012`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dvy/dt = −g.
    → à la place, l'élève commet cette erreur : Signe de g faux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale v(0) = v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__013`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale v(0) = v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__014`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__015`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dvy/dt = −g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__016`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dvy/dt = −g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__017`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dvy/dt = −g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale v(0) = v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__002`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__003`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Points alignés sur une droite décroissante.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__004`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__005`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__006`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__007`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__008`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__009`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__010`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__011`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__012`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.
    → à la place, l'élève commet cette erreur : Parle d'une fonction linéaire passant par l'origine.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__013`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__014`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Points alignés sur une droite décroissante.
    → à la place, l'élève commet cette erreur : Calcule au lieu de justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__015`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.
    → à la place, l'élève commet cette erreur : Parle d'une fonction linéaire passant par l'origine.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__016`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Points alignés sur une droite décroissante.
    → à la place, l'élève commet cette erreur : Calcule au lieu de justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.
    → à la place, l'élève commet cette erreur : Parle d'une fonction linéaire passant par l'origine.

### Fiche `points-de-reglement-au-tennis-de-table__Q4__017`
Question Q4 (0,5 pt) : Justifier sans calcul que ce modèle est en accord avec la figure 3.
Corrigé (pour toi seulement) : Les points sont alignés sur une droite décroissante (fonction affine) : pente négative −g et ordonnée à l'origine v0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Points alignés sur une droite décroissante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien pente ↔ −g et ordonnée à l'origine ↔ v0.
    → à la place, l'élève commet cette erreur : Parle d'une fonction linéaire passant par l'origine.

### Fiche `points-de-reglement-au-tennis-de-table__Q5__002`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux points bien choisis sur la droite.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__003`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__004`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g = −pente.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g ≈ 10 m/s² (ms convertis).
    → à la place, l'élève commet cette erreur : Garde t en ms (g = 0,01).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__005`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g = −pente.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux points bien choisis sur la droite.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__006`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g = −pente.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__007`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g = −pente.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__008`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g = −pente.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__009`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__010`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux points bien choisis sur la droite.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__011`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
    → à la place, l'élève commet cette erreur : Donne g négatif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux points bien choisis sur la droite.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g ≈ 10 m/s² (ms convertis).
    → à la place, l'élève commet cette erreur : Garde t en ms (g = 0,01).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__012`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
    → à la place, l'élève commet cette erreur : Donne g négatif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g ≈ 10 m/s² (ms convertis).
    → à la place, l'élève commet cette erreur : Garde t en ms (g = 0,01).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__013`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
    → à la place, l'élève commet cette erreur : Donne g négatif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux points bien choisis sur la droite.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g ≈ 10 m/s² (ms convertis).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__014`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g ≈ 10 m/s² (ms convertis).
    → à la place, l'élève commet cette erreur : Garde t en ms (g = 0,01).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__015`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g = −pente.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux points bien choisis sur la droite.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g ≈ 10 m/s² (ms convertis).
    → à la place, l'élève commet cette erreur : Garde t en ms (g = 0,01).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__016`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g = −pente.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q5__017`
Question Q5 (0,75 pt) : En déduire une valeur de g.
Corrigé (pour toi seulement) : Pente entre A et B : (0,2 − 3,2)/0,300 = −10 m/s² ⇒ g ≈ 10 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : g = −pente.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux points bien choisis sur la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : g ≈ 10 m/s² (ms convertis).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__002`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__003`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une origine pertinente (frottements, pointage, lecture).
    → à la place, l'élève commet cette erreur : Dit que g change avec la masse de la balle.

### Fiche `points-de-reglement-au-tennis-de-table__Q6__004`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Une origine pertinente (frottements, pointage, lecture).

### Fiche `points-de-reglement-au-tennis-de-table__Q6__005`
Question Q6 (0,5 pt) : Proposer une origine à l'écart avec la valeur de référence 9,81 N/kg.
Corrigé (pour toi seulement) : Frottements de l'air négligés, imprécision du pointage…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une origine pertinente (frottements, pointage, lecture).
    → à la place, l'élève commet cette erreur : Dit que g change avec la masse de la balle.
