# Lot 088 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_088.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La yaourtière
Contexte et données : Système {S} : yaourtière avec 7 pots (700 mL de lait, 2 g de ferments). Chauffage de 8 h : étape A (de 20 °C à 43 °C, durée ΔtA) puis étape B (maintien à 43 °C). Données : 1 kWh = 3 600 kJ ; PA = 150 W ; PB = 20 W ; C = 4,0×10^3 J/K ; θfab = 43 °C ; θamb = 20 °C ; 85 % de l'énergie électrique est transférée au système pendant A. Coûts : 1 kWh = 0,20 € ; 1 L de lait = 1,05 € ; 2 g de ferments = 0,64 € ; 1 yaourt du commerce = 0,35 €. Partie 2 : pot {P} placé au réfrigérateur. Φ = h·S·(θ − θréfri) avec h = 10 W·m^−2·K^−1, S = 0,019 m² ; m = 0,19 kg ; θréfri = 4,0 °C ; θ0 = 30 °C ; cY = 2,5×10^3 J·kg^−1·K^−1. Modèle : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec τ = m·cY/(h·S).

### Fiche `la-yaourtiere__Q5__002`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
    → à la place, l'élève commet cette erreur : Utilise θ0 = 43 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Affirme que le flux reste constant.

### Fiche `la-yaourtiere__Q5__003`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
    → à la place, l'élève commet cette erreur : Utilise θ0 = 43 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Affirme que le flux reste constant.

### Fiche `la-yaourtiere__Q5__004`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
    → à la place, l'élève commet cette erreur : Utilise θ0 = 43 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `la-yaourtiere__Q5__005`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ0 ≈ 4,9 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le flux diminue car l'écart de température diminue.

### Fiche `la-yaourtiere__Q5__006`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Affirme que le flux reste constant.

### Fiche `la-yaourtiere__Q5__007`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ0 ≈ 4,9 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `la-yaourtiere__Q5__008`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
    → à la place, l'élève commet cette erreur : Utilise θ0 = 43 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Affirme que le flux reste constant.

### Fiche `la-yaourtiere__Q5__009`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ0 ≈ 4,9 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Affirme que le flux reste constant.

### Fiche `la-yaourtiere__Q5__010`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ0 ≈ 4,9 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Affirme que le flux reste constant.

### Fiche `la-yaourtiere__Q5__011`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Affirme que le flux reste constant.

### Fiche `la-yaourtiere__Q5__012`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ0 ≈ 4,9 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le flux diminue car l'écart de température diminue.

### Fiche `la-yaourtiere__Q5__013`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
    → à la place, l'élève commet cette erreur : Utilise θ0 = 43 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Affirme que le flux reste constant.

### Fiche `la-yaourtiere__Q5__014`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ0 ≈ 4,9 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le flux diminue car l'écart de température diminue.

### Fiche `la-yaourtiere__Q5__015`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
    → à la place, l'élève commet cette erreur : Utilise θ0 = 43 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `la-yaourtiere__Q5__016`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.

### Fiche `la-yaourtiere__Q5__017`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ0 ≈ 4,9 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le flux diminue car l'écart de température diminue.

### Fiche `la-yaourtiere__Q6__002`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = m·cY·(θf − θ0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__003`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = m·cY·(θf − θ0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ −12 kJ, interprété comme une perte.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-yaourtiere__Q6__004`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θfinale = 4,0 °C (équilibre thermique).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = m·cY·(θf − θ0).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ −12 kJ, interprété comme une perte.
    → à la place, l'élève commet cette erreur : Signe non interprété ou résultat positif présenté comme un gain.

### Fiche `la-yaourtiere__Q6__005`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = m·cY·(θf − θ0).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ −12 kJ, interprété comme une perte.
    → à la place, l'élève commet cette erreur : Signe non interprété ou résultat positif présenté comme un gain.

### Fiche `la-yaourtiere__Q6__006`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = m·cY·(θf − θ0).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ −12 kJ, interprété comme une perte.
    → à la place, l'élève commet cette erreur : Signe non interprété ou résultat positif présenté comme un gain.

### Fiche `la-yaourtiere__Q6__007`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = m·cY·(θf − θ0).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ −12 kJ, interprété comme une perte.
    → à la place, l'élève commet cette erreur : Signe non interprété ou résultat positif présenté comme un gain.

### Fiche `la-yaourtiere__Q6__008`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θfinale = 4,0 °C (équilibre thermique).
    → à la place, l'élève commet cette erreur : Annonce 0 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = m·cY·(θf − θ0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__009`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θfinale = 4,0 °C (équilibre thermique).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = m·cY·(θf − θ0).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__010`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = m·cY·(θf − θ0).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__011`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θfinale = 4,0 °C (équilibre thermique).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = m·cY·(θf − θ0).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__012`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = m·cY·(θf − θ0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__013`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = m·cY·(θf − θ0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__014`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = m·cY·(θf − θ0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__015`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = m·cY·(θf − θ0).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__016`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θfinale = 4,0 °C (équilibre thermique).
    → à la place, l'élève commet cette erreur : Annonce 0 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = m·cY·(θf − θ0).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q6__017`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θfinale = 4,0 °C (équilibre thermique).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = m·cY·(θf − θ0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ −12 kJ, interprété comme une perte.

### Fiche `la-yaourtiere__Q7__002`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 = Q/Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__003`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Δt0 = Q·Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__004`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Δt0 = Q·Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__005`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Δt0 = Q·Φ0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 ≈ 2,4×10^3 s (≈ 40 min).
    → à la place, l'élève commet cette erreur : Oublie de convertir kJ en J.

### Fiche `la-yaourtiere__Q7__006`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 = Q/Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__007`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 = Q/Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__008`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Δt0 = Q·Φ0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 ≈ 2,4×10^3 s (≈ 40 min).
    → à la place, l'élève commet cette erreur : Oublie de convertir kJ en J.

### Fiche `la-yaourtiere__Q7__009`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 = Q/Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__010`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Δt0 = Q·Φ0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 ≈ 2,4×10^3 s (≈ 40 min).
    → à la place, l'élève commet cette erreur : Oublie de convertir kJ en J.

### Fiche `la-yaourtiere__Q7__011`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Δt0 = Q·Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__012`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 = Q/Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__013`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Δt0 = Q·Φ0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 ≈ 2,4×10^3 s (≈ 40 min).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `la-yaourtiere__Q7__014`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Δt0 = Q·Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__015`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Δt0 = Q·Φ0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 ≈ 2,4×10^3 s (≈ 40 min).
    → à la place, l'élève commet cette erreur : Oublie de convertir kJ en J.

### Fiche `la-yaourtiere__Q7__016`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__017`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt0 = Q/Φ0.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q9__002`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).
    → à la place, l'élève commet cette erreur : Calcule τ = h·S/(m·cY).

### Fiche `la-yaourtiere__Q9__003`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).
    → à la place, l'élève commet cette erreur : Compare sans commenter.
