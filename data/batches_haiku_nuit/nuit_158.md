# Lot 158 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_158.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Slam dunk au golf
Contexte et données : Radar placé derrière la joueuse : fE = 21,125 GHz ; |Δf| = 2·fE·v/c ; mesure |Δf| = 4 225 Hz. c = 3,00×10^8 m/s ; g = 9,81 m/s². Balle de masse m = 46 g, centre de masse G à h = 3,0 cm du sol, à d = 1,5×10^2 m du trou ; vitesse initiale v0 faisant l'angle α avec Ox ; frottements et rotation négligés ; référentiel terrestre galiléen, repère (O, i, j) avec j vers le haut. Slam dunk : la balle tombe directement dans le trou (y(d) = 0). Joueuse amateure : α = 39°, v0 = 30 m/s.

### Fiche `slam-dunk-au-golf__Q4__014`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Constantes déterminées par les conditions initiales sur la vitesse.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position : x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.

### Fiche `slam-dunk-au-golf__Q4__015`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position : x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `slam-dunk-au-golf__Q4__016`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Constantes déterminées par les conditions initiales sur la vitesse.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position : x(0) = 0, y(0) = h.

### Fiche `slam-dunk-au-golf__Q4__017`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Constantes déterminées par les conditions initiales sur la vitesse.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position : x(0) = 0, y(0) = h.

### Fiche `slam-dunk-au-golf__Q5__002`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/(v0·cos α).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : sin α/cos α = tan α.

### Fiche `slam-dunk-au-golf__Q5__003`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Terme en x² correct.
    → à la place, l'élève commet cette erreur : Oublie le carré de cos α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : sin α/cos α = tan α.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `slam-dunk-au-golf__Q5__004`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Terme en x² correct.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : sin α/cos α = tan α.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `slam-dunk-au-golf__Q5__005`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : sin α/cos α = tan α.

### Fiche `slam-dunk-au-golf__Q5__006`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : sin α/cos α = tan α.

### Fiche `slam-dunk-au-golf__Q5__007`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : sin α/cos α = tan α.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `slam-dunk-au-golf__Q5__008`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/(v0·cos α).
    → à la place, l'élève commet cette erreur : Remplace t par x/v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : sin α/cos α = tan α.

### Fiche `slam-dunk-au-golf__Q5__009`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/(v0·cos α).
    → à la place, l'élève commet cette erreur : Remplace t par x/v0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Terme en x² correct.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : sin α/cos α = tan α.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `slam-dunk-au-golf__Q5__010`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/(v0·cos α).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : sin α/cos α = tan α.

### Fiche `slam-dunk-au-golf__Q5__011`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/(v0·cos α).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : sin α/cos α = tan α.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `slam-dunk-au-golf__Q5__012`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/(v0·cos α).
    → à la place, l'élève commet cette erreur : Remplace t par x/v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : sin α/cos α = tan α.

### Fiche `slam-dunk-au-golf__Q5__013`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/(v0·cos α).
    → à la place, l'élève commet cette erreur : Remplace t par x/v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : sin α/cos α = tan α.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `slam-dunk-au-golf__Q5__014`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : sin α/cos α = tan α.

### Fiche `slam-dunk-au-golf__Q5__015`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Terme en x² correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : sin α/cos α = tan α.

### Fiche `slam-dunk-au-golf__Q5__016`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination du temps : t = x/(v0·cos α).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Terme en x² correct.
    → à la place, l'élève commet cette erreur : Oublie le carré de cos α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : sin α/cos α = tan α.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `slam-dunk-au-golf__Q5__017`
Question Q5 (0,75 pt) : En déduire l'équation de la trajectoire y(x) = −½·g·x²/(v0·cos α)² + x·tan α + h.
Corrigé (pour toi seulement) : t = x/(v0·cos α) injecté dans y(t) : y = −½g·x²/(v0 cos α)² + v0 sin α·x/(v0 cos α) + h = −½g·x²/(v0 cos α)² + x·tan α + h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/(v0·cos α).
    → à la place, l'élève commet cette erreur : Remplace t par x/v0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Terme en x² correct.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : sin α/cos α = tan α.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `slam-dunk-au-golf__Q6__002`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__003`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0.
    → à la place, l'élève commet cette erreur : Cite g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__004`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0.
    → à la place, l'élève commet cette erreur : Cite g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α.
    → à la place, l'élève commet cette erreur : Cite la masse de la balle.

### Fiche `slam-dunk-au-golf__Q6__005`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0.
    → à la place, l'élève commet cette erreur : Cite g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `slam-dunk-au-golf__Q6__006`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__007`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__008`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0.
    → à la place, l'élève commet cette erreur : Cite g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__009`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__010`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α.
    → à la place, l'élève commet cette erreur : Cite la masse de la balle.

### Fiche `slam-dunk-au-golf__Q6__011`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__012`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__013`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__014`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0.
    → à la place, l'élève commet cette erreur : Cite g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α.
    → à la place, l'élève commet cette erreur : Cite la masse de la balle.

### Fiche `slam-dunk-au-golf__Q6__015`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0.
    → à la place, l'élève commet cette erreur : Cite g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `slam-dunk-au-golf__Q6__016`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α.

### Fiche `slam-dunk-au-golf__Q6__017`
Question Q6 (0,5 pt) : Indiquer les paramètres initiaux sur lesquels la joueuse peut agir pour réussir le slam dunk.
Corrigé (pour toi seulement) : La vitesse initiale v0 et l'angle α (h est fixée par le tee).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0.
    → à la place, l'élève commet cette erreur : Cite g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `slam-dunk-au-golf__Q7__002`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : h = 3,0 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(150) ≈ −82 m (ou portée ≈ 90 m).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : la balle tombe avant le trou.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.

### Fiche `slam-dunk-au-golf__Q7__003`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : h = 3,0 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Slam dunk raté.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `slam-dunk-au-golf__Q7__004`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(150) ≈ −82 m (ou portée ≈ 90 m).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : la balle tombe avant le trou.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.

### Fiche `slam-dunk-au-golf__Q7__005`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h en m (0,030) et d = 150 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : la balle tombe avant le trou.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.

### Fiche `slam-dunk-au-golf__Q7__006`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : h = 3,0 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Slam dunk raté.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `slam-dunk-au-golf__Q7__007`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h en m (0,030) et d = 150 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : la balle tombe avant le trou.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.

### Fiche `slam-dunk-au-golf__Q7__008`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h en m (0,030) et d = 150 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.

### Fiche `slam-dunk-au-golf__Q7__009`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : y(d) = 0 (ou portée = d).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : h = 3,0 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(150) ≈ −82 m (ou portée ≈ 90 m).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Slam dunk raté.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `slam-dunk-au-golf__Q7__010`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Résoudre y(x) = 0 : portée ≈ 90 m < 150 m.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h en m (0,030) et d = 150 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : la balle tombe avant le trou.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.

### Fiche `slam-dunk-au-golf__Q7__011`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : h = 3,0 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : la balle tombe avant le trou.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.

### Fiche `slam-dunk-au-golf__Q7__012`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : y(d) = 0 (ou portée = d).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : h = 3,0 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(150) ≈ −82 m (ou portée ≈ 90 m).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Slam dunk raté.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `slam-dunk-au-golf__Q7__013`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h en m (0,030) et d = 150 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : la balle tombe avant le trou.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.

### Fiche `slam-dunk-au-golf__Q7__014`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : y(d) = 0 (ou portée = d).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(150) ≈ −82 m (ou portée ≈ 90 m).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Slam dunk raté.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `slam-dunk-au-golf__Q7__015`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h en m (0,030) et d = 150 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(150) ≈ −82 m (ou portée ≈ 90 m).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Slam dunk raté.
