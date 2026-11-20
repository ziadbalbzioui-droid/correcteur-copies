# Lot 085 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_085.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-wemba-mania__Q3__012`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__013`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__014`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vy0 = 5,0 m/s (lecture à t = 0).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `la-wemba-mania__Q3__015`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__016`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__017`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q4__002`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__003`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__004`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : tan α = vy0/vx = 1,25 ⇒ α ≈ 51°.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__005`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation trigonométrique correcte pour α.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__006`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation trigonométrique correcte pour α.
    → à la place, l'élève commet cette erreur : Utilise tan α = vx/vy0 (angle complémentaire, 39°).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__007`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
    → à la place, l'élève commet cette erreur : Additionne les composantes : v0 = 9,0 m/s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation trigonométrique correcte pour α.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__008`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ 51° (calculatrice en degrés).
    → à la place, l'élève commet cette erreur : Calculatrice en radians (α ≈ 0,90).

### Fiche `la-wemba-mania__Q4__009`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__010`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
    → à la place, l'élève commet cette erreur : Additionne les composantes : v0 = 9,0 m/s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation trigonométrique correcte pour α.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ 51° (calculatrice en degrés).
    → à la place, l'élève commet cette erreur : Calculatrice en radians (α ≈ 0,90).

### Fiche `la-wemba-mania__Q4__011`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ 51° (calculatrice en degrés).
    → à la place, l'élève commet cette erreur : Calculatrice en radians (α ≈ 0,90).

### Fiche `la-wemba-mania__Q4__012`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__013`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
    → à la place, l'élève commet cette erreur : Additionne les composantes : v0 = 9,0 m/s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation trigonométrique correcte pour α.
    → à la place, l'élève commet cette erreur : Utilise tan α = vx/vy0 (angle complémentaire, 39°).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ 51° (calculatrice en degrés).
    → à la place, l'élève commet cette erreur : Calculatrice en radians (α ≈ 0,90).

### Fiche `la-wemba-mania__Q4__014`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__015`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation trigonométrique correcte pour α.
    → à la place, l'élève commet cette erreur : Utilise tan α = vx/vy0 (angle complémentaire, 39°).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ 51° (calculatrice en degrés).
    → à la place, l'élève commet cette erreur : Calculatrice en radians (α ≈ 0,90).

### Fiche `la-wemba-mania__Q4__016`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__017`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation trigonométrique correcte pour α.
    → à la place, l'élève commet cette erreur : Utilise tan α = vx/vy0 (angle complémentaire, 39°).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : α ≈ 51° (calculatrice en degrés).
    → à la place, l'élève commet cette erreur : Calculatrice en radians (α ≈ 0,90).

### Fiche `la-wemba-mania__Q5__002`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen et bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Ajoute une force de poussée « du lancer ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__003`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen et bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__004`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__005`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen et bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__006`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__007`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen et bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__008`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : ax = 0 et ay = −g.
    → à la place, l'élève commet cette erreur : Écrit ay = +g (orientation de l'axe ignorée).

### Fiche `la-wemba-mania__Q5__009`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__010`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen et bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Ajoute une force de poussée « du lancer ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : ax = 0 et ay = −g.
    → à la place, l'élève commet cette erreur : Écrit ay = +g (orientation de l'axe ignorée).

### Fiche `la-wemba-mania__Q5__011`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__012`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen et bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : ax = 0 et ay = −g.
    → à la place, l'élève commet cette erreur : Écrit ay = +g (orientation de l'axe ignorée).

### Fiche `la-wemba-mania__Q5__013`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen et bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Ajoute une force de poussée « du lancer ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : ax = 0 et ay = −g.
    → à la place, l'élève commet cette erreur : Écrit ay = +g (orientation de l'axe ignorée).

### Fiche `la-wemba-mania__Q5__014`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__015`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__016`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__017`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q6__002`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v pour obtenir x(t), y(t).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.
    → à la place, l'élève commet cette erreur : Écrit −g·t² au lieu de −½·g·t².

### Fiche `la-wemba-mania__Q6__003`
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

### Fiche `la-wemba-mania__Q6__004`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.

### Fiche `la-wemba-mania__Q6__005`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.
    → à la place, l'élève commet cette erreur : Prend y0 = 0.

### Fiche `la-wemba-mania__Q6__006`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.
    → à la place, l'élève commet cette erreur : Écrit −g·t² au lieu de −½·g·t².

### Fiche `la-wemba-mania__Q6__007`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.
    → à la place, l'élève commet cette erreur : Écrit −g·t² au lieu de −½·g·t².

### Fiche `la-wemba-mania__Q6__008`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a pour obtenir v(t).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v pour obtenir x(t), y(t).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.

### Fiche `la-wemba-mania__Q6__009`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a pour obtenir v(t).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v pour obtenir x(t), y(t).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `la-wemba-mania__Q6__010`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.

### Fiche `la-wemba-mania__Q6__011`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.

### Fiche `la-wemba-mania__Q6__012`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a pour obtenir v(t).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.
    → à la place, l'élève commet cette erreur : Écrit −g·t² au lieu de −½·g·t².

### Fiche `la-wemba-mania__Q6__013`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v pour obtenir x(t), y(t).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.
