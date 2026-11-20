# Lot 081 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_081.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La viscosité du glycérol
Contexte et données : Bille métallique de masse m et de rayon R lâchée sans vitesse initiale dans un fluide ; axe Oz vertical vers le bas. Forces : poids P ; poussée d'Archimède A, verticale vers le haut, A = ρF·VF·g ; frottement F, vertical vers le haut, F = k·v. Référentiel terrestre galiléen. Solution admise : v = vlim·(1 − e^(−t/τ)), τ = m/k. Autre expression : k = 6π·η·R. Données : m = 3,30×10^−5 kg ; Vbille = 4,19×10^−9 m³ ; R = 1,00×10^−3 m ; ρglycérol = 1 260 kg/m³ ; g = 9,81 m/s² ; L = 5,0×10^−1 m ; expérience 1 : Δt = 50,9 s. Document 3 (η en kg·m^−1·s^−1) : 1,47 ; 1,50 ; 1,48 ; 1,45 ; 1,52 ; 1,46. u(moyenne) = σn−1/√N ; σn−1 = 2,6×10^−2 ; ηref = 1,49 ; compatibilité : |X − Xref|/u(X).

### Fiche `la-viscosite-du-glycerol__Q10__004`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil (2).
    → à la place, l'élève commet cette erreur : Compare l'écart brut 0,01 sans tenir compte de l'incertitude.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__005`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil (2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__006`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil (2).
    → à la place, l'élève commet cette erreur : Compare l'écart brut 0,01 sans tenir compte de l'incertitude.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesures fiables / compatibles.
    → à la place, l'élève commet cette erreur : Conclut « non fiable » car η̄ ≠ ηref.

### Fiche `la-viscosite-du-glycerol__Q10__007`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil (2).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesures fiables / compatibles.
    → à la place, l'élève commet cette erreur : Conclut « non fiable » car η̄ ≠ ηref.

### Fiche `la-viscosite-du-glycerol__Q10__008`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil (2).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__009`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil (2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__010`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil (2).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesures fiables / compatibles.
    → à la place, l'élève commet cette erreur : Conclut « non fiable » car η̄ ≠ ηref.

### Fiche `la-viscosite-du-glycerol__Q10__011`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil (2).
    → à la place, l'élève commet cette erreur : Compare l'écart brut 0,01 sans tenir compte de l'incertitude.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__012`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil (2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__013`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil (2).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__014`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil (2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__015`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil (2).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__016`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil (2).
    → à la place, l'élève commet cette erreur : Compare l'écart brut 0,01 sans tenir compte de l'incertitude.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesures fiables / compatibles.
    → à la place, l'élève commet cette erreur : Conclut « non fiable » car η̄ ≠ ηref.

### Fiche `la-viscosite-du-glycerol__Q10__017`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil (2).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesures fiables / compatibles.
    → à la place, l'élève commet cette erreur : Conclut « non fiable » car η̄ ≠ ηref.

### Fiche `la-viscosite-du-glycerol__Q1__002`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système et référentiel galiléen précisés.
    → à la place, l'élève commet cette erreur : Système et référentiel non précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__003`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__004`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__005`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__006`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + A + F = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit P − A − F = m·a sans vecteurs ni projection.

### Fiche `la-viscosite-du-glycerol__Q1__007`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__008`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système et référentiel galiléen précisés.
    → à la place, l'élève commet cette erreur : Système et référentiel non précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__009`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + A + F = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit P − A − F = m·a sans vecteurs ni projection.

### Fiche `la-viscosite-du-glycerol__Q1__010`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système et référentiel galiléen précisés.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + A + F = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `la-viscosite-du-glycerol__Q1__011`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + A + F = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `la-viscosite-du-glycerol__Q1__012`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__013`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système et référentiel galiléen précisés.
    → à la place, l'élève commet cette erreur : Système et référentiel non précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__014`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__015`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système et référentiel galiléen précisés.
    → à la place, l'élève commet cette erreur : Système et référentiel non précisés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + A + F = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit P − A − F = m·a sans vecteurs ni projection.

### Fiche `la-viscosite-du-glycerol__Q1__016`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système et référentiel galiléen précisés.
    → à la place, l'élève commet cette erreur : Système et référentiel non précisés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + A + F = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit P − A − F = m·a sans vecteurs ni projection.

### Fiche `la-viscosite-du-glycerol__Q1__017`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q2__002`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Signes corrects : P positif, A et F négatifs.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : az = dv/dt, d'où l'équation (1).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `la-viscosite-du-glycerol__Q2__003`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q2__004`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : az = dv/dt, d'où l'équation (1).
    → à la place, l'élève commet cette erreur : Ne justifie pas az = dv/dt.

### Fiche `la-viscosite-du-glycerol__Q2__005`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection sur Oz orienté vers le bas.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : az = dv/dt, d'où l'équation (1).
    → à la place, l'élève commet cette erreur : Ne justifie pas az = dv/dt.

### Fiche `la-viscosite-du-glycerol__Q2__006`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection sur Oz orienté vers le bas.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
    → à la place, l'élève commet cette erreur : Poussée d'Archimède comptée positivement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : az = dv/dt, d'où l'équation (1).
    → à la place, l'élève commet cette erreur : Ne justifie pas az = dv/dt.

### Fiche `la-viscosite-du-glycerol__Q2__007`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection sur Oz orienté vers le bas.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Signes corrects : P positif, A et F négatifs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q2__008`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection sur Oz orienté vers le bas.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : az = dv/dt, d'où l'équation (1).
    → à la place, l'élève commet cette erreur : Ne justifie pas az = dv/dt.

### Fiche `la-viscosite-du-glycerol__Q2__009`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
    → à la place, l'élève commet cette erreur : Poussée d'Archimède comptée positivement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : az = dv/dt, d'où l'équation (1).
    → à la place, l'élève commet cette erreur : Ne justifie pas az = dv/dt.

### Fiche `la-viscosite-du-glycerol__Q2__010`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Signes corrects : P positif, A et F négatifs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q2__011`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection sur Oz orienté vers le bas.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Signes corrects : P positif, A et F négatifs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q2__012`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
    → à la place, l'élève commet cette erreur : Poussée d'Archimède comptée positivement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q2__013`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection sur Oz orienté vers le bas.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Signes corrects : P positif, A et F négatifs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q2__014`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
    → à la place, l'élève commet cette erreur : Poussée d'Archimède comptée positivement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q2__015`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection sur Oz orienté vers le bas.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Signes corrects : P positif, A et F négatifs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q2__016`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Signes corrects : P positif, A et F négatifs.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : az = dv/dt, d'où l'équation (1).
    → à la place, l'élève commet cette erreur : Ne justifie pas az = dv/dt.

### Fiche `la-viscosite-du-glycerol__Q2__017`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Signes corrects : P positif, A et F négatifs.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : az = dv/dt, d'où l'équation (1).
    → à la place, l'élève commet cette erreur : Ne justifie pas az = dv/dt.

### Fiche `la-viscosite-du-glycerol__Q3__002`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Annonce un mouvement uniformément accéléré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Dit que a = g.

### Fiche `la-viscosite-du-glycerol__Q3__003`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `la-viscosite-du-glycerol__Q3__004`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Dit que a = g.

### Fiche `la-viscosite-du-glycerol__Q3__005`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
