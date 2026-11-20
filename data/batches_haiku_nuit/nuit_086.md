# Lot 086 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_086.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La Wemba-mania (lancer franc)
Contexte et données : Lancer franc de Victor Wembanyama ; ligne de lancer franc à 4,2 m du centre du panier. Ballon soumis uniquement à son poids, référentiel terrestre galiléen. Données : g = 9,81 m/s² ; diamètre du ballon d = 25 cm ; diamètre du panier D = 0,45 m ; hauteur du cerceau h = 3,05 m. À t = 0, le ballon quitte la main en G0 (x0 = 0 ; y0 = h = 3,05 m). Lectures : figure 2, x(t) est une droite passant par l'origine modélisée par x = 4,0·t ; figure 3, vy(t) est une droite décroissante d'ordonnée à l'origine vy0 = 5,0 m/s. Le joueur lâche le ballon à la verticale de la ligne de lancer franc.

### Fiche `la-wemba-mania__Q6__014`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.

### Fiche `la-wemba-mania__Q6__015`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.

### Fiche `la-wemba-mania__Q6__016`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.

### Fiche `la-wemba-mania__Q6__017`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a pour obtenir v(t).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v pour obtenir x(t), y(t).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `la-wemba-mania__Q7__002`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Remplace x par t sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__003`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Remplace x par t sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et coefficients −0,31 et 1,3 retrouvés.
    → à la place, l'élève commet cette erreur : Oublie de mettre 4,0 au carré : −1,2x².

### Fiche `la-wemba-mania__Q7__004`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Remplace x par t sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et coefficients −0,31 et 1,3 retrouvés.
    → à la place, l'élève commet cette erreur : Oublie de mettre 4,0 au carré : −1,2x².

### Fiche `la-wemba-mania__Q7__005`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et coefficients −0,31 et 1,3 retrouvés.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-wemba-mania__Q7__006`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/4,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__007`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__008`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/4,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__009`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Remplace x par t sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et coefficients −0,31 et 1,3 retrouvés.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-wemba-mania__Q7__010`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/4,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__011`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__012`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__013`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__014`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Remplace x par t sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__015`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Remplace x par t sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__016`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/4,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q7__017`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Remplace x par t sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et coefficients −0,31 et 1,3 retrouvés.

### Fiche `la-wemba-mania__Q8__002`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.
    → à la place, l'élève commet cette erreur : Conclut sans tenir compte des diamètres du ballon et du panier.

### Fiche `la-wemba-mania__Q8__003`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__004`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
    → à la place, l'élève commet cette erreur : Cherche la hauteur maximale de la trajectoire à la place.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y ≈ 3,04 m (ou x ≈ 4,19 m).
    → à la place, l'élève commet cette erreur : Erreur de calcul : oublie le carré de 4,2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__005`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
    → à la place, l'élève commet cette erreur : Cherche la hauteur maximale de la trajectoire à la place.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y ≈ 3,04 m (ou x ≈ 4,19 m).
    → à la place, l'élève commet cette erreur : Erreur de calcul : oublie le carré de 4,2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.
    → à la place, l'élève commet cette erreur : Conclut sans tenir compte des diamètres du ballon et du panier.

### Fiche `la-wemba-mania__Q8__006`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
    → à la place, l'élève commet cette erreur : Cherche la hauteur maximale de la trajectoire à la place.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__007`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__008`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__009`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__010`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
    → à la place, l'élève commet cette erreur : Cherche la hauteur maximale de la trajectoire à la place.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__011`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__012`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
    → à la place, l'élève commet cette erreur : Cherche la hauteur maximale de la trajectoire à la place.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y ≈ 3,04 m (ou x ≈ 4,19 m).
    → à la place, l'élève commet cette erreur : Erreur de calcul : oublie le carré de 4,2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.
    → à la place, l'élève commet cette erreur : Conclut sans tenir compte des diamètres du ballon et du panier.

### Fiche `la-wemba-mania__Q8__013`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__014`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__015`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.

### Fiche `la-wemba-mania__Q8__016`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.
    → à la place, l'élève commet cette erreur : Conclut sans tenir compte des diamètres du ballon et du panier.

### Fiche `la-wemba-mania__Q8__017`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y ≈ 3,04 m (ou x ≈ 4,19 m).
    → à la place, l'élève commet cette erreur : Erreur de calcul : oublie le carré de 4,2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.
    → à la place, l'élève commet cette erreur : Conclut sans tenir compte des diamètres du ballon et du panier.

---
## Exercice : La yaourtière
Contexte et données : Système {S} : yaourtière avec 7 pots (700 mL de lait, 2 g de ferments). Chauffage de 8 h : étape A (de 20 °C à 43 °C, durée ΔtA) puis étape B (maintien à 43 °C). Données : 1 kWh = 3 600 kJ ; PA = 150 W ; PB = 20 W ; C = 4,0×10^3 J/K ; θfab = 43 °C ; θamb = 20 °C ; 85 % de l'énergie électrique est transférée au système pendant A. Coûts : 1 kWh = 0,20 € ; 1 L de lait = 1,05 € ; 2 g de ferments = 0,64 € ; 1 yaourt du commerce = 0,35 €. Partie 2 : pot {P} placé au réfrigérateur. Φ = h·S·(θ − θréfri) avec h = 10 W·m^−2·K^−1, S = 0,019 m² ; m = 0,19 kg ; θréfri = 4,0 °C ; θ0 = 30 °C ; cY = 2,5×10^3 J·kg^−1·K^−1. Modèle : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec τ = m·cY/(h·S).

### Fiche `la-yaourtiere__Q1__002`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^3×23 = 9,2×10^4 J.

### Fiche `la-yaourtiere__Q1__003`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.
    → à la place, l'élève commet cette erreur : Convertit seulement une des températures en kelvins (Δθ faux).

### Fiche `la-yaourtiere__Q1__004`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.

### Fiche `la-yaourtiere__Q1__005`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.
    → à la place, l'élève commet cette erreur : Convertit seulement une des températures en kelvins (Δθ faux).

### Fiche `la-yaourtiere__Q1__006`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
    → à la place, l'élève commet cette erreur : Utilise Q = m·c·Δθ avec la masse de lait seule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.
    → à la place, l'élève commet cette erreur : Convertit seulement une des températures en kelvins (Δθ faux).

### Fiche `la-yaourtiere__Q1__007`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
    → à la place, l'élève commet cette erreur : Utilise Q = m·c·Δθ avec la masse de lait seule.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^3×23 = 9,2×10^4 J.

### Fiche `la-yaourtiere__Q1__008`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^3×23 = 9,2×10^4 J.

### Fiche `la-yaourtiere__Q1__009`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.
    → à la place, l'élève commet cette erreur : Convertit seulement une des températures en kelvins (Δθ faux).

### Fiche `la-yaourtiere__Q1__010`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
    → à la place, l'élève commet cette erreur : Utilise Q = m·c·Δθ avec la masse de lait seule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-yaourtiere__Q1__011`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^3×23 = 9,2×10^4 J.

### Fiche `la-yaourtiere__Q1__012`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^3×23 = 9,2×10^4 J.

### Fiche `la-yaourtiere__Q1__013`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-yaourtiere__Q1__014`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.
    → à la place, l'élève commet cette erreur : Convertit seulement une des températures en kelvins (Δθ faux).

### Fiche `la-yaourtiere__Q1__015`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^3×23 = 9,2×10^4 J.
