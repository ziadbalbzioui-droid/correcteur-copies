# Lot 137 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_137.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Physique et raccordements routiers
Contexte et données : Une clothoïde raccorde une ligne droite à un arc de cercle : l'accélération y augmente linéairement avec le temps jusqu'à une valeur maximale constante sur l'arc de cercle. Figure 2 : sur la portion rectiligne OP, l'accélération est nulle. Référentiel terrestre galiléen. Véhicule assimilé à un point M, vitesse de norme constante v = 15,0 m/s. Programme Python : lignes 11 et 12, vx.append((x[i+1]-x[i])/dt) et vy.append((y[i+1]-y[i])/dt). Tableau (t en s ; a en m/s²) : 1,50 → 0,1587 ; 3,00 → 0,3218 ; 4,50 → 0,4824 ; 6,00 → 0,6411 ; 7,50 → 0,8070 ; 9,00 → 0,9506. Arc de cercle de centre C et de rayon r = 75,0 m. Forces : poids P, réaction R de la chaussée, frottement f (dans le plan vertical perpendiculaire à la route) ; cinq schémas proposés, seul le schéma 5 montre P et R qui se compensent et f dirigée vers C. Véhicule de 1 200 kg : f maximale de 10 400 N sur chaussée sèche et de 7 200 N sur chaussée humide. Plusieurs panneaux de limitation de vitesse sont proposés.

### Fiche `physique-et-raccordement-routier__Q1__004`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `physique-et-raccordement-routier__Q1__005`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q1__006`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q1__007`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Dit « uniforme » sans « rectiligne ».

### Fiche `physique-et-raccordement-routier__Q1__008`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Annonce un mouvement circulaire.

### Fiche `physique-et-raccordement-routier__Q1__009`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q1__010`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q1__011`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Annonce un mouvement circulaire.

### Fiche `physique-et-raccordement-routier__Q1__012`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q1__013`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q1__014`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `physique-et-raccordement-routier__Q1__015`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q1__016`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q1__017`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q2__002`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `physique-et-raccordement-routier__Q2__003`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `physique-et-raccordement-routier__Q2__004`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idem pour vy, avec une syntaxe cohérente avec le programme.

### Fiche `physique-et-raccordement-routier__Q2__005`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `physique-et-raccordement-routier__Q2__006`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Multiplie par dt au lieu de diviser.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `physique-et-raccordement-routier__Q2__007`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Multiplie par dt au lieu de diviser.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idem pour vy, avec une syntaxe cohérente avec le programme.

### Fiche `physique-et-raccordement-routier__Q2__008`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `physique-et-raccordement-routier__Q2__009`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Multiplie par dt au lieu de diviser.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `physique-et-raccordement-routier__Q2__010`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `physique-et-raccordement-routier__Q2__011`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `physique-et-raccordement-routier__Q2__012`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idem pour vy, avec une syntaxe cohérente avec le programme.

### Fiche `physique-et-raccordement-routier__Q2__013`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idem pour vy, avec une syntaxe cohérente avec le programme.

### Fiche `physique-et-raccordement-routier__Q2__014`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idem pour vy, avec une syntaxe cohérente avec le programme.

### Fiche `physique-et-raccordement-routier__Q2__015`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `physique-et-raccordement-routier__Q2__016`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `physique-et-raccordement-routier__Q2__017`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Multiplie par dt au lieu de diviser.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idem pour vy, avec une syntaxe cohérente avec le programme.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `physique-et-raccordement-routier__Q3__002`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : rapport a/t, ou tracé de a(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a/t ≈ 0,107 pour toutes les valeurs.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__003`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
    → à la place, l'élève commet cette erreur : Dit seulement « a augmente quand t augmente ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a/t ≈ 0,107 pour toutes les valeurs.
    → à la place, l'élève commet cette erreur : Ne calcule qu'un seul rapport.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__004`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
    → à la place, l'élève commet cette erreur : Dit seulement « a augmente quand t augmente ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité, donc augmentation linéaire.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `physique-et-raccordement-routier__Q3__005`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__006`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : rapport a/t, ou tracé de a(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__007`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__008`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : rapport a/t, ou tracé de a(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__009`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a/t ≈ 0,107 pour toutes les valeurs.
    → à la place, l'élève commet cette erreur : Ne calcule qu'un seul rapport.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité, donc augmentation linéaire.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `physique-et-raccordement-routier__Q3__010`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__011`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
    → à la place, l'élève commet cette erreur : Dit seulement « a augmente quand t augmente ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité, donc augmentation linéaire.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `physique-et-raccordement-routier__Q3__012`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : rapport a/t, ou tracé de a(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a/t ≈ 0,107 pour toutes les valeurs.
    → à la place, l'élève commet cette erreur : Ne calcule qu'un seul rapport.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__013`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__014`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : rapport a/t, ou tracé de a(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a/t ≈ 0,107 pour toutes les valeurs.
    → à la place, l'élève commet cette erreur : Ne calcule qu'un seul rapport.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__015`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a/t ≈ 0,107 pour toutes les valeurs.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__016`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : rapport a/t, ou tracé de a(t).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a/t ≈ 0,107 pour toutes les valeurs.
    → à la place, l'élève commet cette erreur : Ne calcule qu'un seul rapport.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité, donc augmentation linéaire.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `physique-et-raccordement-routier__Q3__017`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : rapport a/t, ou tracé de a(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a/t ≈ 0,107 pour toutes les valeurs.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q5__002`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression générale de a dans Frenet.
    → à la place, l'élève commet cette erreur : Inverse les composantes normale et tangentielle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v constante ⇒ dv/dt = 0.
    → à la place, l'élève commet cette erreur : Affirme sans justifier.

### Fiche `physique-et-raccordement-routier__Q5__003`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v constante ⇒ dv/dt = 0.
    → à la place, l'élève commet cette erreur : Affirme sans justifier.

### Fiche `physique-et-raccordement-routier__Q5__004`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q5__005`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.
