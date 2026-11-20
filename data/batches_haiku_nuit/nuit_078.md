# Lot 078 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_078.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__014`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de l'énergie mécanique entre les deux états.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 19,5 m/s ≈ 70 km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__015`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de l'énergie mécanique entre les deux états.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 19,5 m/s ≈ 70 km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__016`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de l'énergie mécanique entre les deux états.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 19,5 m/s ≈ 70 km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__017`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de l'énergie mécanique entre les deux états.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(v0² + 2g(h0 − h)).
    → à la place, l'élève commet cette erreur : Signe de (h0 − h) inversé (v > v0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 19,5 m/s ≈ 70 km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion en km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__002`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton citée et appliquée (poids seul).
    → à la place, l'élève commet cette erreur : Loi non citée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__003`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton citée et appliquée (poids seul).
    → à la place, l'élève commet cette erreur : Loi non citée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__004`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton citée et appliquée (poids seul).
    → à la place, l'élève commet cette erreur : Loi non citée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; az = −g.
    → à la place, l'élève commet cette erreur : az = +g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__005`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton citée et appliquée (poids seul).
    → à la place, l'élève commet cette erreur : Loi non citée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; az = −g.
    → à la place, l'élève commet cette erreur : az = +g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__006`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton citée et appliquée (poids seul).
    → à la place, l'élève commet cette erreur : Loi non citée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; az = −g.
    → à la place, l'élève commet cette erreur : az = +g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__007`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton citée et appliquée (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__008`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton citée et appliquée (poids seul).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__009`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton citée et appliquée (poids seul).
    → à la place, l'élève commet cette erreur : Loi non citée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; az = −g.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__010`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton citée et appliquée (poids seul).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; az = −g.
    → à la place, l'élève commet cette erreur : az = +g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__011`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton citée et appliquée (poids seul).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; az = −g.
    → à la place, l'élève commet cette erreur : az = +g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__012`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton citée et appliquée (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__013`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton citée et appliquée (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__014`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton citée et appliquée (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__015`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton citée et appliquée (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__016`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton citée et appliquée (poids seul).
    → à la place, l'élève commet cette erreur : Loi non citée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; az = −g.
    → à la place, l'élève commet cette erreur : az = +g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__017`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton citée et appliquée (poids seul).
    → à la place, l'élève commet cette erreur : Loi non citée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__002`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__003`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a avec les conditions initiales sur v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__004`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a avec les conditions initiales sur v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__005`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__006`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__007`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a avec les conditions initiales sur v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__008`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a avec les conditions initiales sur v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__009`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, z(0) = h.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__010`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, z(0) = h.
    → à la place, l'élève commet cette erreur : z(0) = 0.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__011`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a avec les conditions initiales sur v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, z(0) = h.
    → à la place, l'élève commet cette erreur : z(0) = 0.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__012`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a avec les conditions initiales sur v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, z(0) = h.
    → à la place, l'élève commet cette erreur : z(0) = 0.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__013`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, z(0) = h.
    → à la place, l'élève commet cette erreur : z(0) = 0.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__014`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__015`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a avec les conditions initiales sur v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales x(0) = 0, z(0) = h.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__016`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__017`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__002`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Résoudre l'équation du second degré z(t) = 0.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0 (quelques cm), calculatrice en degrés.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__003`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0 (quelques cm), calculatrice en degrés.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__004`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0 (quelques cm), calculatrice en degrés.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__005`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
    → à la place, l'élève commet cette erreur : Calcule x(3,97) au lieu de z.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__006`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0 (quelques cm), calculatrice en degrés.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__007`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__008`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
    → à la place, l'élève commet cette erreur : Calcule x(3,97) au lieu de z.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__009`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
    → à la place, l'élève commet cette erreur : Calcule x(3,97) au lieu de z.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__010`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__011`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
    → à la place, l'élève commet cette erreur : Calcule x(3,97) au lieu de z.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__012`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
    → à la place, l'élève commet cette erreur : Calcule x(3,97) au lieu de z.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__013`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
    → à la place, l'élève commet cette erreur : Calcule x(3,97) au lieu de z.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__014`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__015`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0 (quelques cm), calculatrice en degrés.
