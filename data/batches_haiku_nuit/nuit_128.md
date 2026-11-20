# Lot 128 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_128.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Mouvement sur un plan incliné
Contexte et données : Mobile sur un plan incliné à θ = 30°, mouvement rectiligne selon Ox (axe le long du plan), référentiel terrestre galiléen, départ de O sans vitesse ; frottements non pris en compte dans le modèle. m = 0,275 kg ; g = 9,80 m/s². Modèle : ax = 4,92 m/s², ay = 0 ; vx = ax·t ; x = ½·ax·t². Mesures : figure 3a, x(0,3 s) ≈ 0,18 m ; figure 3b, v(t) est une droite passant par l'origine, avec v ≈ 1,9 m/s à t = 0,40 s.

### Fiche `mouvement-sur-un-plan-incline__Q4__002`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q4__003`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,22 m.
    → à la place, l'élève commet cette erreur : Oublie le carré de t (0,74 m).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `mouvement-sur-un-plan-incline__Q4__004`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,22 m.
    → à la place, l'élève commet cette erreur : Oublie le carré de t (0,74 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q4__005`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,22 m.
    → à la place, l'élève commet cette erreur : Oublie le carré de t (0,74 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q4__006`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `mouvement-sur-un-plan-incline__Q4__007`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q4__008`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,22 m.
    → à la place, l'élève commet cette erreur : Oublie le carré de t (0,74 m).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `mouvement-sur-un-plan-incline__Q4__009`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `mouvement-sur-un-plan-incline__Q4__010`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,22 m.
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q4__011`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q4__012`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `mouvement-sur-un-plan-incline__Q4__013`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q4__014`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,22 m.
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `mouvement-sur-un-plan-incline__Q4__015`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `mouvement-sur-un-plan-incline__Q4__016`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q4__017`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,22 m.
    → à la place, l'élève commet cette erreur : Oublie le carré de t (0,74 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q5__002`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,18 m.
    → à la place, l'élève commet cette erreur : Lit la vitesse sur la figure 3b.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur mesurée plus petite que le modèle.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements négligés.
    → à la place, l'élève commet cette erreur : Attribue l'écart à g mal connu.

### Fiche `mouvement-sur-un-plan-incline__Q5__003`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,18 m.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur mesurée plus petite que le modèle.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements négligés.
    → à la place, l'élève commet cette erreur : Attribue l'écart à g mal connu.

### Fiche `mouvement-sur-un-plan-incline__Q5__004`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur mesurée plus petite que le modèle.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q5__005`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,22 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q5__006`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,22 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q5__007`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements négligés.
    → à la place, l'élève commet cette erreur : Attribue l'écart à g mal connu.

### Fiche `mouvement-sur-un-plan-incline__Q5__008`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,22 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q5__009`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,22 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q5__010`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,18 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q5__011`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,22 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q5__012`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,18 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q5__013`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur mesurée plus petite que le modèle.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements négligés.
    → à la place, l'élève commet cette erreur : Attribue l'écart à g mal connu.

### Fiche `mouvement-sur-un-plan-incline__Q5__014`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur mesurée plus petite que le modèle.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements négligés.
    → à la place, l'élève commet cette erreur : Attribue l'écart à g mal connu.

### Fiche `mouvement-sur-un-plan-incline__Q5__015`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,22 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements négligés.
    → à la place, l'élève commet cette erreur : Attribue l'écart à g mal connu.

### Fiche `mouvement-sur-un-plan-incline__Q5__016`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,22 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements négligés.
    → à la place, l'élève commet cette erreur : Attribue l'écart à g mal connu.

### Fiche `mouvement-sur-un-plan-incline__Q5__017`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x ≈ 0,18 m.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q6__002`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = coefficient directeur de v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a ≈ 4,8 m/s².

### Fiche `mouvement-sur-un-plan-incline__Q6__003`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = coefficient directeur de v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de deux points de la droite.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a ≈ 4,8 m/s².

### Fiche `mouvement-sur-un-plan-incline__Q6__004`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Calcule v/t en un seul point lu sur la figure 3a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Unité m/s.

### Fiche `mouvement-sur-un-plan-incline__Q6__005`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Calcule v/t en un seul point lu sur la figure 3a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Unité m/s.

### Fiche `mouvement-sur-un-plan-incline__Q6__006`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de deux points de la droite.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Unité m/s.

### Fiche `mouvement-sur-un-plan-incline__Q6__007`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Calcule v/t en un seul point lu sur la figure 3a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `mouvement-sur-un-plan-incline__Q6__008`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = coefficient directeur de v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a ≈ 4,8 m/s².

### Fiche `mouvement-sur-un-plan-incline__Q6__009`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Calcule v/t en un seul point lu sur la figure 3a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de deux points de la droite.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Unité m/s.

### Fiche `mouvement-sur-un-plan-incline__Q6__010`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Calcule v/t en un seul point lu sur la figure 3a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Unité m/s.

### Fiche `mouvement-sur-un-plan-incline__Q6__011`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a ≈ 4,8 m/s².

### Fiche `mouvement-sur-un-plan-incline__Q6__012`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Calcule v/t en un seul point lu sur la figure 3a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Unité m/s.

### Fiche `mouvement-sur-un-plan-incline__Q6__013`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de deux points de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².

### Fiche `mouvement-sur-un-plan-incline__Q6__014`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Calcule v/t en un seul point lu sur la figure 3a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Unité m/s.

### Fiche `mouvement-sur-un-plan-incline__Q6__015`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = coefficient directeur de v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a ≈ 4,8 m/s².

### Fiche `mouvement-sur-un-plan-incline__Q6__016`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = coefficient directeur de v(t).
    → à la place, l'élève commet cette erreur : Calcule v/t en un seul point lu sur la figure 3a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de deux points de la droite.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Unité m/s.

### Fiche `mouvement-sur-un-plan-incline__Q6__017`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = coefficient directeur de v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a ≈ 4,8 m/s².

### Fiche `mouvement-sur-un-plan-incline__Q7__002`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__003`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 4,8 vs 4,92.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas exactement la même valeur.
    → à la place, l'élève commet cette erreur : Affirme que c'est exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.
