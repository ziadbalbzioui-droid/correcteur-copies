# Lot 102 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_102.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `le-molkky__Q7__014`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `le-molkky__Q7__015`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
    → à la place, l'élève commet cette erreur : Em = Ec * Ep.

### Fiche `le-molkky__Q7__016`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
    → à la place, l'élève commet cette erreur : Em = Ec * Ep.

### Fiche `le-molkky__Q7__017`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).

### Fiche `le-molkky__Q8__002`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Attribue C sans justifier la conservation.

### Fiche `le-molkky__Q8__003`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Ep (altitude qui augmente au début).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = Ec (vitesse qui diminue au début).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = Em constante (conservation, poids seul).

### Fiche `le-molkky__Q8__004`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).

### Fiche `le-molkky__Q8__005`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Ep (altitude qui augmente au début).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = Ec (vitesse qui diminue au début).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Attribue C sans justifier la conservation.

### Fiche `le-molkky__Q8__006`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
    → à la place, l'élève commet cette erreur : Inverse Ec et Ep.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-molkky__Q8__007`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Ep (altitude qui augmente au début).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-molkky__Q8__008`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
    → à la place, l'élève commet cette erreur : Inverse Ec et Ep.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `le-molkky__Q8__009`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Ep (altitude qui augmente au début).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = Em constante (conservation, poids seul).

### Fiche `le-molkky__Q8__010`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
    → à la place, l'élève commet cette erreur : Inverse Ec et Ep.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Attribue C sans justifier la conservation.

### Fiche `le-molkky__Q8__011`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
    → à la place, l'élève commet cette erreur : Inverse Ec et Ep.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = Ec (vitesse qui diminue au début).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Attribue C sans justifier la conservation.

### Fiche `le-molkky__Q8__012`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
    → à la place, l'élève commet cette erreur : Inverse Ec et Ep.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = Ec (vitesse qui diminue au début).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Attribue C sans justifier la conservation.

### Fiche `le-molkky__Q8__013`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Ep (altitude qui augmente au début).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = Ec (vitesse qui diminue au début).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = Em constante (conservation, poids seul).

### Fiche `le-molkky__Q8__014`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
    → à la place, l'élève commet cette erreur : Inverse Ec et Ep.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = Ec (vitesse qui diminue au début).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `le-molkky__Q8__015`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Ep (altitude qui augmente au début).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = Em constante (conservation, poids seul).

### Fiche `le-molkky__Q8__016`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
    → à la place, l'élève commet cette erreur : Inverse Ec et Ep.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).
    → à la place, l'élève commet cette erreur : Attribue C sans justifier la conservation.

### Fiche `le-molkky__Q8__017`
Question Q8 (0,75 pt) : Attribuer chaque courbe (A, B, C) de la figure 4 à l'énergie représentée. Justifier.
Corrigé (pour toi seulement) : Au début, le bâton monte et ralentit : Ep = m·g·y augmente (courbe A), Ec diminue (courbe B). Em = Ec + Ep reste constante (pas de frottement) : courbe C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Ep (altitude qui augmente au début).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = Ec (vitesse qui diminue au début).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = Em constante (conservation, poids seul).

### Fiche `le-molkky__Q9__002`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.

### Fiche `le-molkky__Q9__003`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de vol ≈ 0,7 s (Ep = 0).
    → à la place, l'élève commet cette erreur : Prend la date du sommet de la trajectoire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Utilise sin au lieu de cos dans x(t).

### Fiche `le-molkky__Q9__004`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de vol ≈ 0,7 s (Ep = 0).
    → à la place, l'élève commet cette erreur : Prend la date du sommet de la trajectoire.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.

### Fiche `le-molkky__Q9__005`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Utilise sin au lieu de cos dans x(t).

### Fiche `le-molkky__Q9__006`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de vol ≈ 0,7 s (Ep = 0).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Utilise sin au lieu de cos dans x(t).

### Fiche `le-molkky__Q9__007`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.

### Fiche `le-molkky__Q9__008`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-molkky__Q9__009`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.

### Fiche `le-molkky__Q9__010`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de vol ≈ 0,7 s (Ep = 0).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.

### Fiche `le-molkky__Q9__011`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-molkky__Q9__012`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de vol ≈ 0,7 s (Ep = 0).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Utilise sin au lieu de cos dans x(t).

### Fiche `le-molkky__Q9__013`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Utilise sin au lieu de cos dans x(t).

### Fiche `le-molkky__Q9__014`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-molkky__Q9__015`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de vol ≈ 0,7 s (Ep = 0).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.

### Fiche `le-molkky__Q9__016`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée de vol ≈ 0,7 s (Ep = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.

### Fiche `le-molkky__Q9__017`
Question Q9 (0,5 pt) : Déterminer la durée de vol et en déduire que la partie est remportée, avec les équations horaires.
Corrigé (pour toi seulement) : Ep s'annule (bâton au sol) à t ≈ 0,7 s. x(0,7) = 4,9×cos 30°×0,7 ≈ 3,0 m : le bâton atteint la quille 9.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de vol ≈ 0,7 s (Ep = 0).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(0,7 s) ≈ 3,0 m : quille 9 atteinte.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

---
## Exercice : Le réfrigérateur
Contexte et données : Partie 1 : bouteille d'eau S, VS = 1,5 L, ρS = 1,00 kg/L, cS = 4,18×10^3 J·K^−1·kg^−1, θidéale = 16 °C. Loi de Newton : Φ = α·(θréfri − θ(t)) reçu par S, α = 0,50 W/K. Modèle : θ(t) = A·e^(−t/τ) + B. Lectures sur la figure 1 : θ(0) ≈ 20,5 °C, asymptote ≈ 7,0 °C, la tangente à l'origine coupe l'asymptote à t ≈ 12×10^3 s. Équation différentielle : dθ/dt + θ/τ = θréfri/τ, avec τ = ρS·VS·cS/α. Solution : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec θ0 = 20,4 °C et θréfri = 6,8 °C. Partie 2 : air assimilé à un gaz parfait, PV = nRT, R = 8,314 J·K^−1·mol^−1, Vréfri = 0,15 m³, Tamb = 293 K, Pamb = 1 009,1×10^2 Pa, g = 9,8 N/kg ; porte fermée : système fermé ; température stabilisée à 277 K ; pression réellement mesurée à 277 K ≈ 1 009,1×10^2 Pa. Figure 2 : 3 s après la fermeture, Pintérieure ≈ 1 008,55×10^2 Pa. Porte assimilée à une plaque de surface 1,2 m².

### Fiche `le-refrigerateur__Q10__002`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__003`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système non fermé : entrée d'air par les joints.
    → à la place, l'élève commet cette erreur : Invoque une erreur de mesure du thermomètre.

### Fiche `le-refrigerateur__Q10__004`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__005`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__006`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système non fermé : entrée d'air par les joints.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `le-refrigerateur__Q10__007`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système non fermé : entrée d'air par les joints.
    → à la place, l'élève commet cette erreur : Invoque une erreur de mesure du thermomètre.

### Fiche `le-refrigerateur__Q10__008`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__009`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__010`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__011`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__012`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__013`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système non fermé : entrée d'air par les joints.

### Fiche `le-refrigerateur__Q10__014`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système non fermé : entrée d'air par les joints.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-refrigerateur__Q10__015`
Question Q10 (0,25 pt) : Indiquer une raison possible de l'écart entre le calcul et la pression réellement mesurée (≈ 1 009,1×10^2 Pa).
Corrigé (pour toi seulement) : Le réfrigérateur n'est pas parfaitement étanche : de l'air entre par les joints pendant le refroidissement, n n'est pas constant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système non fermé : entrée d'air par les joints.
