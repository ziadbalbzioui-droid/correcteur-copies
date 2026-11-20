# Lot 144 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_144.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `points-de-reglement-au-tennis-de-table__Q18__002`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même ordre de grandeur.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__003`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__004`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même ordre de grandeur.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__005`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Confond ordre de grandeur et égalité.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__006`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__007`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion ≈ 100 km/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même ordre de grandeur.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__008`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Confond ordre de grandeur et égalité.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__009`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion ≈ 100 km/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même ordre de grandeur.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__010`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Confond ordre de grandeur et égalité.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__011`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion ≈ 100 km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Confond ordre de grandeur et égalité.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__012`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Confond ordre de grandeur et égalité.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__013`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Confond ordre de grandeur et égalité.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__014`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Confond ordre de grandeur et égalité.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__015`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion ≈ 100 km/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même ordre de grandeur.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__016`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `points-de-reglement-au-tennis-de-table__Q18__017`
Question Q18 (0,5 pt) : Indiquer si la vitesse du joueur amateur est du même ordre de grandeur que le record du monde (112,5 km/h).
Corrigé (pour toi seulement) : 27,8 m/s × 3,6 ≈ 100 km/h : même ordre de grandeur (10^2 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion ≈ 100 km/h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même ordre de grandeur.
    → à la place, l'élève commet cette erreur : Confond ordre de grandeur et égalité.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__002`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__003`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__004`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__005`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__006`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__007`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__008`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton avec le poids seul.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__009`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__010`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton avec le poids seul.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__011`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__012`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__013`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__014`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton avec le poids seul.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__015`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__016`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton avec le poids seul.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q1__017`
Question Q1 (0,5 pt) : Exprimer les composantes ax et ay de l'accélération de M.
Corrigé (pour toi seulement) : Système {balle}, poids seul, 2e loi de Newton : a = g ⇒ ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton avec le poids seul.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__002`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement vertical : vx = 0.
    → à la place, l'élève commet cette erreur : Dit que vx est constante non nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__003`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement vertical : vx = 0.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__004`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__005`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__006`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(vx² + vy²) = vy.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__007`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement vertical : vx = 0.
    → à la place, l'élève commet cette erreur : Dit que vx est constante non nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__008`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement vertical : vx = 0.
    → à la place, l'élève commet cette erreur : Dit que vx est constante non nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__009`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__010`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__011`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__012`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement vertical : vx = 0.
    → à la place, l'élève commet cette erreur : Dit que vx est constante non nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__013`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement vertical : vx = 0.
    → à la place, l'élève commet cette erreur : Dit que vx est constante non nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__014`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(vx² + vy²) = vy.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__015`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(vx² + vy²) = vy.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__016`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(vx² + vy²) = vy.

### Fiche `points-de-reglement-au-tennis-de-table__Q2__017`
Question Q2 (0,5 pt) : Justifier, avec la figure 2, que la norme de la vitesse est assimilable à vy.
Corrigé (pour toi seulement) : Mouvement vertical : vx = 0, donc v = √(vx² + vy²) = |vy| = vy (vy > 0 en montée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement vertical : vx = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(vx² + vy²) = vy.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__002`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dvy/dt = −g.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.
    → à la place, l'élève commet cette erreur : Oublie la constante.

### Fiche `points-de-reglement-au-tennis-de-table__Q3__003`
Question Q3 (0,75 pt) : En déduire que v(t) = −g·t + v0.
Corrigé (pour toi seulement) : dvy/dt = ay = −g ⇒ vy = −g·t + C ; à t = 0, vy = v0 ⇒ C = v0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dvy/dt = −g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale v(0) = v0.
