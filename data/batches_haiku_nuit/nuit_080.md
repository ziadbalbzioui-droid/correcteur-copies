# Lot 080 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_080.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La physique s'invite sur un terrain de rugby
Contexte et données : Chandelle au rugby : ballon assimilé à un point G, référentiel terrestre galiléen, axes (Ox, Oz) avec Oz vers le haut, frottements négligés. g = 9,81 m/s² ; v0 = 20,5 m/s (l'énoncé écrit km/h par erreur ; le corrigé utilise m/s) ; h = 90 cm ; α = 70°. Le joueur récupère le ballon à t = 3,82 s. Julien Marchand sprinte à 25,7 km/h en moyenne. Programme Python : ligne 8, m = 0.440 (kg) ; ligne 9, g = 9.81 ; ligne 26, … = (vx**2 + vz**2)**(1/2) ; ligne 27, … = 0.5 * m * v**2 ; lignes 28 (Ep) et 29 (Em) à compléter, avec Ep = 0 si z = 0. Figure 3 : courbe 1 constante ; courbe 2 faible au départ, maximale au sommet ; courbe 3 élevée au départ, minimale au sommet. Le ballon est récupéré à 2,90 m d'altitude.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__002`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 27 : énergie cinétique.
    → à la place, l'élève commet cette erreur : Ligne 27 : énergie mécanique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__003`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__004`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 26 : norme de la vitesse.
    → à la place, l'élève commet cette erreur : Ligne 26 : « accélération ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__005`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__006`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__007`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 26 : norme de la vitesse.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__008`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__009`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 27 : énergie cinétique.
    → à la place, l'élève commet cette erreur : Ligne 27 : énergie mécanique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__010`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 27 : énergie cinétique.
    → à la place, l'élève commet cette erreur : Ligne 27 : énergie mécanique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__011`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 27 : énergie cinétique.
    → à la place, l'élève commet cette erreur : Ligne 27 : énergie mécanique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__012`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__013`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 26 : norme de la vitesse.
    → à la place, l'élève commet cette erreur : Ligne 26 : « accélération ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__014`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 27 : énergie cinétique.
    → à la place, l'élève commet cette erreur : Ligne 27 : énergie mécanique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__015`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 26 : norme de la vitesse.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__016`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 26 : norme de la vitesse.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__017`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 27 : énergie cinétique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__002`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = 0.5*m*v**2.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep.
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__003`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__004`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = 0.5*m*v**2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep.
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__005`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = 0.5*m*v**2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep.
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__006`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ep = m*g*z.
    → à la place, l'élève commet cette erreur : Ep = m*g*h (h constant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__007`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__008`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = 0.5*m*v**2.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ep = m*g*z.
    → à la place, l'élève commet cette erreur : Ep = m*g*h (h constant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__009`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = 0.5*m*v**2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__010`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ep = m*g*z.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep.
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__011`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__012`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = 0.5*m*v**2.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__013`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep.
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__014`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__015`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__016`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__017`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ep = m*g*z.
    → à la place, l'élève commet cette erreur : Ep = m*g*h (h constant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__002`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 1 = Em (constante).
    → à la place, l'élève commet cette erreur : Attribue sans justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__003`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 1 = Em (constante).
    → à la place, l'élève commet cette erreur : Attribue sans justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__004`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 1 = Em (constante).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Inverse Ep et Ec.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__005`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 1 = Em (constante).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = Ep, courbe 3 = Ec, justifiées.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__006`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 1 = Em (constante).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Inverse Ep et Ec.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__007`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 1 = Em (constante).
    → à la place, l'élève commet cette erreur : Attribue sans justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Inverse Ep et Ec.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__008`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 1 = Em (constante).
    → à la place, l'élève commet cette erreur : Attribue sans justifier.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = Ep, courbe 3 = Ec, justifiées.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__009`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 1 = Em (constante).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Inverse Ep et Ec.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__010`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 1 = Em (constante).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = Ep, courbe 3 = Ec, justifiées.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__011`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 1 = Em (constante).
    → à la place, l'élève commet cette erreur : Attribue sans justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Inverse Ep et Ec.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__012`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 1 = Em (constante).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = Ep, courbe 3 = Ec, justifiées.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__013`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 1 = Em (constante).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Inverse Ep et Ec.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__014`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 1 = Em (constante).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = Ep, courbe 3 = Ec, justifiées.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__015`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 1 = Em (constante).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Inverse Ep et Ec.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__016`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 1 = Em (constante).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__017`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 1 = Em (constante).
    → à la place, l'élève commet cette erreur : Attribue sans justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.
    → à la place, l'élève commet cette erreur : Inverse Ep et Ec.

---
## Exercice : La viscosité du glycérol
Contexte et données : Bille métallique de masse m et de rayon R lâchée sans vitesse initiale dans un fluide ; axe Oz vertical vers le bas. Forces : poids P ; poussée d'Archimède A, verticale vers le haut, A = ρF·VF·g ; frottement F, vertical vers le haut, F = k·v. Référentiel terrestre galiléen. Solution admise : v = vlim·(1 − e^(−t/τ)), τ = m/k. Autre expression : k = 6π·η·R. Données : m = 3,30×10^−5 kg ; Vbille = 4,19×10^−9 m³ ; R = 1,00×10^−3 m ; ρglycérol = 1 260 kg/m³ ; g = 9,81 m/s² ; L = 5,0×10^−1 m ; expérience 1 : Δt = 50,9 s. Document 3 (η en kg·m^−1·s^−1) : 1,47 ; 1,50 ; 1,48 ; 1,45 ; 1,52 ; 1,46. u(moyenne) = σn−1/√N ; σn−1 = 2,6×10^−2 ; ηref = 1,49 ; compatibilité : |X − Xref|/u(X).

### Fiche `la-viscosite-du-glycerol__Q10__002`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil (2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__003`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil (2).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesures fiables / compatibles.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
