# Lot 084 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_084.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-viscosite-du-glycerol__Q9__010`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 1,48.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√N ≈ 0,011.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.

### Fiche `la-viscosite-du-glycerol__Q9__011`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.

### Fiche `la-viscosite-du-glycerol__Q9__012`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.

### Fiche `la-viscosite-du-glycerol__Q9__013`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 1,48.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.

### Fiche `la-viscosite-du-glycerol__Q9__014`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 1,48.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.

### Fiche `la-viscosite-du-glycerol__Q9__015`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.

### Fiche `la-viscosite-du-glycerol__Q9__016`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.
    → à la place, l'élève commet cette erreur : Garde 5 décimales sur l'incertitude.

### Fiche `la-viscosite-du-glycerol__Q9__017`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

---
## Exercice : La Wemba-mania (lancer franc)
Contexte et données : Lancer franc de Victor Wembanyama ; ligne de lancer franc à 4,2 m du centre du panier. Ballon soumis uniquement à son poids, référentiel terrestre galiléen. Données : g = 9,81 m/s² ; diamètre du ballon d = 25 cm ; diamètre du panier D = 0,45 m ; hauteur du cerceau h = 3,05 m. À t = 0, le ballon quitte la main en G0 (x0 = 0 ; y0 = h = 3,05 m). Lectures : figure 2, x(t) est une droite passant par l'origine modélisée par x = 4,0·t ; figure 3, vy(t) est une droite décroissante d'ordonnée à l'origine vy0 = 5,0 m/s. Le joueur lâche le ballon à la verticale de la ligne de lancer franc.

### Fiche `la-wemba-mania__Q1__002`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Conclut à un mouvement uniformément accéléré.

### Fiche `la-wemba-mania__Q1__003`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme selon Ox.

### Fiche `la-wemba-mania__Q1__004`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme selon Ox.

### Fiche `la-wemba-mania__Q1__005`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(t) linéaire / droite sur la figure 2, donc vx constante.
    → à la place, l'élève commet cette erreur : Affirme « uniforme » sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-wemba-mania__Q1__006`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Conclut à un mouvement uniformément accéléré.

### Fiche `la-wemba-mania__Q1__007`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(t) linéaire / droite sur la figure 2, donc vx constante.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Conclut à un mouvement uniformément accéléré.

### Fiche `la-wemba-mania__Q1__008`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme selon Ox.

### Fiche `la-wemba-mania__Q1__009`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Conclut à un mouvement uniformément accéléré.

### Fiche `la-wemba-mania__Q1__010`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(t) linéaire / droite sur la figure 2, donc vx constante.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme selon Ox.

### Fiche `la-wemba-mania__Q1__011`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `la-wemba-mania__Q1__012`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(t) linéaire / droite sur la figure 2, donc vx constante.
    → à la place, l'élève commet cette erreur : Affirme « uniforme » sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `la-wemba-mania__Q1__013`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme selon Ox.

### Fiche `la-wemba-mania__Q1__014`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(t) linéaire / droite sur la figure 2, donc vx constante.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Conclut à un mouvement uniformément accéléré.

### Fiche `la-wemba-mania__Q1__015`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(t) linéaire / droite sur la figure 2, donc vx constante.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Conclut à un mouvement uniformément accéléré.

### Fiche `la-wemba-mania__Q1__016`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.

### Fiche `la-wemba-mania__Q1__017`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(t) linéaire / droite sur la figure 2, donc vx constante.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Conclut à un mouvement uniformément accéléré.

### Fiche `la-wemba-mania__Q2__002`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = dx/dt = coefficient directeur de la droite.
    → à la place, l'élève commet cette erreur : Lit une valeur de x au lieu de la pente.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = 4,0 m/s avec unité.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `la-wemba-mania__Q2__003`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = 4,0 m/s avec unité.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `la-wemba-mania__Q2__004`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = dx/dt = coefficient directeur de la droite.
    → à la place, l'élève commet cette erreur : Lit une valeur de x au lieu de la pente.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = 4,0 m/s avec unité.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-wemba-mania__Q2__005`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = dx/dt = coefficient directeur de la droite.
    → à la place, l'élève commet cette erreur : Lit une valeur de x au lieu de la pente.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = 4,0 m/s avec unité.
    → à la place, l'élève commet cette erreur : Unité absente ou en m.

### Fiche `la-wemba-mania__Q2__006`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = 4,0 m/s avec unité.
    → à la place, l'élève commet cette erreur : Unité absente ou en m.

### Fiche `la-wemba-mania__Q2__007`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q2__008`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = dx/dt = coefficient directeur de la droite.
    → à la place, l'élève commet cette erreur : Lit une valeur de x au lieu de la pente.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = 4,0 m/s avec unité.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-wemba-mania__Q2__009`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q2__010`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q2__011`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q2__012`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = dx/dt = coefficient directeur de la droite.
    → à la place, l'élève commet cette erreur : Lit une valeur de x au lieu de la pente.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q2__013`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q2__014`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = 4,0 m/s avec unité.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-wemba-mania__Q2__015`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q2__016`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q2__017`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q3__002`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__003`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__004`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__005`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__006`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vy0 = 5,0 m/s (lecture à t = 0).
    → à la place, l'élève commet cette erreur : Donne la pente (−9,8) au lieu de l'ordonnée à l'origine.

### Fiche `la-wemba-mania__Q3__007`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__008`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__009`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vy0 = 5,0 m/s (lecture à t = 0).
    → à la place, l'élève commet cette erreur : Donne la pente (−9,8) au lieu de l'ordonnée à l'origine.

### Fiche `la-wemba-mania__Q3__010`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vy0 = 5,0 m/s (lecture à t = 0).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `la-wemba-mania__Q3__011`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vy0 = 5,0 m/s (lecture à t = 0).
    → à la place, l'élève commet cette erreur : Donne la pente (−9,8) au lieu de l'ordonnée à l'origine.
