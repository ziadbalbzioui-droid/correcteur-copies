# Lot 09 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_09.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-viscosite-du-glycerol__Q1__000`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q1__001`
Question Q1 (0,5 pt) : Appliquer la seconde loi de Newton à la bille et établir la relation entre a, P, A, F et m.
Corrigé (pour toi seulement) : Système {bille}, référentiel terrestre galiléen : P + A + F = m·a (vecteurs).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système et référentiel galiléen précisés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + A + F = m·a (vecteurs).

### Fiche `la-viscosite-du-glycerol__Q2__000`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection sur Oz orienté vers le bas.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
    → à la place, l'élève commet cette erreur : Poussée d'Archimède comptée positivement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q2__001`
Question Q2 (0,75 pt) : Montrer que m·dv/dt = −k·v + m·g − ρF·VF·g.
Corrigé (pour toi seulement) : Projection sur Oz (vers le bas) : m·g − ρF·VF·g − k·v = m·az = m·dv/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection sur Oz orienté vers le bas.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Signes corrects : P positif, A et F négatifs.
    → à la place, l'élève commet cette erreur : Poussée d'Archimède comptée positivement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : az = dv/dt, d'où l'équation (1).

### Fiche `la-viscosite-du-glycerol__Q3__000`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__001`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Annonce un mouvement uniformément accéléré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Dit que a = g.

### Fiche `la-viscosite-du-glycerol__Q4__000`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dv/dt = 0 en régime permanent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.
    → à la place, l'élève commet cette erreur : k = vlim/(g(m − ρF·VF)).

### Fiche `la-viscosite-du-glycerol__Q4__001`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dv/dt = 0 en régime permanent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-viscosite-du-glycerol__Q5__000`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__001`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q6__000`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de η.
    → à la place, l'élève commet cette erreur : Place 6πR au numérateur.

### Fiche `la-viscosite-du-glycerol__Q6__001`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de η.
    → à la place, l'élève commet cette erreur : Place 6πR au numérateur.

### Fiche `la-viscosite-du-glycerol__Q7__000`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,82×10^−3 m/s.

### Fiche `la-viscosite-du-glycerol__Q7__001`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,82×10^−3 m/s.
    → à la place, l'élève commet cette erreur : Calcule Δt/L.

### Fiche `la-viscosite-du-glycerol__Q8__000`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VF = Vbille.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kg·m^−1·s^−1.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `la-viscosite-du-glycerol__Q8__001`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VF = Vbille.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q9__000`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.

### Fiche `la-viscosite-du-glycerol__Q9__001`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 1,48.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

---
## Exercice : La Wemba-mania (lancer franc)
Contexte et données : Lancer franc de Victor Wembanyama ; ligne de lancer franc à 4,2 m du centre du panier. Ballon soumis uniquement à son poids, référentiel terrestre galiléen. Données : g = 9,81 m/s² ; diamètre du ballon d = 25 cm ; diamètre du panier D = 0,45 m ; hauteur du cerceau h = 3,05 m. À t = 0, le ballon quitte la main en G0 (x0 = 0 ; y0 = h = 3,05 m). Lectures : figure 2, x(t) est une droite passant par l'origine modélisée par x = 4,0·t ; figure 3, vy(t) est une droite décroissante d'ordonnée à l'origine vy0 = 5,0 m/s. Le joueur lâche le ballon à la verticale de la ligne de lancer franc.

### Fiche `la-wemba-mania__Q1__000`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x(t) linéaire / droite sur la figure 2, donc vx constante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-wemba-mania__Q1__001`
Question Q1 (0,5 pt) : Donner, en justifiant, la nature du mouvement du ballon selon l'axe Ox.
Corrigé (pour toi seulement) : x(t) est une fonction linéaire du temps (figure 2), donc vx = dx/dt = constante : le mouvement selon Ox est uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : x(t) linéaire / droite sur la figure 2, donc vx constante.
    → à la place, l'élève commet cette erreur : Affirme « uniforme » sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme selon Ox.
    → à la place, l'élève commet cette erreur : Conclut à un mouvement uniformément accéléré.

### Fiche `la-wemba-mania__Q2__000`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = dx/dt = coefficient directeur de la droite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q2__001`
Question Q2 (0,5 pt) : Déterminer, à l'aide de la figure 2, la valeur de vx.
Corrigé (pour toi seulement) : vx = dx/dt = coefficient directeur de x(t) = 4,0·t, donc vx = 4,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx = dx/dt = coefficient directeur de la droite.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx = 4,0 m/s avec unité.

### Fiche `la-wemba-mania__Q3__000`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vy0 = 5,0 m/s (lecture à t = 0).

### Fiche `la-wemba-mania__Q3__001`
Question Q3 (0,25 pt) : Déterminer, à l'aide de la figure 3, la valeur de vy0.
Corrigé (pour toi seulement) : Ordonnée à l'origine de vy(t) : vy0 = 5,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vy0 = 5,0 m/s (lecture à t = 0).
    → à la place, l'élève commet cette erreur : Donne la pente (−9,8) au lieu de l'ordonnée à l'origine.

### Fiche `la-wemba-mania__Q4__000`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation trigonométrique correcte pour α.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q4__001`
Question Q4 (0,75 pt) : En déduire la valeur de la vitesse initiale v0 et de l'angle α avec l'horizontale.
Corrigé (pour toi seulement) : v0 = √(vx² + vy0²) = √(4,0² + 5,0²) ≈ 6,4 m/s ; sin α = vy0/v0 (ou tan α = vy0/vx) ⇒ α ≈ 51°.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 = √(vx² + vy0²) ≈ 6,4 m/s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation trigonométrique correcte pour α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : α ≈ 51° (calculatrice en degrés).

### Fiche `la-wemba-mania__Q5__000`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen et bilan des forces (poids seul).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q5__001`
Question Q5 (0,75 pt) : Exprimer ax(t) et ay(t) en utilisant la loi de Newton.
Corrigé (pour toi seulement) : Système {ballon}, référentiel terrestre galiléen, seul le poids : m·a = m·g ⇒ a = g. Projection : ax = 0 ; ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel galiléen et bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Ajoute une force de poussée « du lancer ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : ax = 0 et ay = −g.

### Fiche `la-wemba-mania__Q6__000`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
    → à la place, l'élève commet cette erreur : Oublie les constantes d'intégration.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v pour obtenir x(t), y(t).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.

### Fiche `la-wemba-mania__Q6__001`
Question Q6 (1 pt) : Montrer que x(t) = 4,0·t et y(t) = −4,9·t² + 5,0·t + 3,05.
Corrigé (pour toi seulement) : Primitives de a : vx = v0x = 4,0 ; vy = −g·t + vy0. Primitives de v avec x(0) = 0, y(0) = h : x = 4,0·t ; y = −½·g·t² + 5,0·t + 3,05 = −4,9·t² + 5,0·t + 3,05.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a pour obtenir v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des conditions initiales sur la vitesse (constantes = v0x, vy0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v pour obtenir x(t), y(t).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position (x0 = 0, y0 = 3,05) et ½g = 4,9.
    → à la place, l'élève commet cette erreur : Prend y0 = 0.

### Fiche `la-wemba-mania__Q7__001`
Question Q7 (0,5 pt) : Montrer que la trajectoire peut être modélisée par y = −0,31x² + 1,3x + 3,05.
Corrigé (pour toi seulement) : t = x/4,0 injecté dans y(t) : y = −4,9·x²/16 + 5,0·x/4,0 + 3,05 = −0,31x² + 1,3x + 3,05.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination du temps : t = x/4,0.
    → à la place, l'élève commet cette erreur : Remplace x par t sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et coefficients −0,31 et 1,3 retrouvés.
    → à la place, l'élève commet cette erreur : Oublie de mettre 4,0 au carré : −1,2x².

### Fiche `la-wemba-mania__Q8__000`
Question Q8 (0,75 pt) : Déterminer, par le calcul, si le lancer franc est réussi sans toucher le cercle du panier. (Résolution de problème.)
Corrigé (pour toi seulement) : Pour x = 4,2 m : y = −0,31×4,2² + 1,3×4,2 + 3,05 ≈ 3,04 m ≈ h : le centre du ballon passe au centre du panier ; le ballon (25 cm) a environ 10 cm de marge de chaque côté dans le panier (45 cm) : lancer réussi sans toucher le cercle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 4,2 m (ou x pour y = 3,05 m).
    → à la place, l'élève commet cette erreur : Cherche la hauteur maximale de la trajectoire à la place.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y ≈ 3,04 m (ou x ≈ 4,19 m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion utilisant les diamètres (marge ≈ 10 cm de chaque côté) : panier réussi.
    → à la place, l'élève commet cette erreur : Conclut sans tenir compte des diamètres du ballon et du panier.

---
## Exercice : La yaourtière
Contexte et données : Système {S} : yaourtière avec 7 pots (700 mL de lait, 2 g de ferments). Chauffage de 8 h : étape A (de 20 °C à 43 °C, durée ΔtA) puis étape B (maintien à 43 °C). Données : 1 kWh = 3 600 kJ ; PA = 150 W ; PB = 20 W ; C = 4,0×10^3 J/K ; θfab = 43 °C ; θamb = 20 °C ; 85 % de l'énergie électrique est transférée au système pendant A. Coûts : 1 kWh = 0,20 € ; 1 L de lait = 1,05 € ; 2 g de ferments = 0,64 € ; 1 yaourt du commerce = 0,35 €. Partie 2 : pot {P} placé au réfrigérateur. Φ = h·S·(θ − θréfri) avec h = 10 W·m^−2·K^−1, S = 0,019 m² ; m = 0,19 kg ; θréfri = 4,0 °C ; θ0 = 30 °C ; cY = 2,5×10^3 J·kg^−1·K^−1. Modèle : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec τ = m·cY/(h·S).

### Fiche `la-yaourtiere__Q1__001`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^3×23 = 9,2×10^4 J.

### Fiche `la-yaourtiere__Q2__000`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__001`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q3__001`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,35 € : argument vérifié.

### Fiche `la-yaourtiere__Q5__000`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ0 ≈ 4,9 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le flux diminue car l'écart de température diminue.

### Fiche `la-yaourtiere__Q5__001`
Question Q5 (0,75 pt) : Calculer le flux thermique initial Φ0 et indiquer, en justifiant, comment varie le flux au cours du temps.
Corrigé (pour toi seulement) : Φ0 = h·S·(θ0 − θréfri) = 10×0,019×(30 − 4,0) ≈ 4,9 W. θ diminue donc (θ − θréfri) diminue : le flux diminue au cours du temps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ0 ≈ 4,9 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le flux diminue car l'écart de température diminue.
    → à la place, l'élève commet cette erreur : Affirme que le flux reste constant.

### Fiche `la-yaourtiere__Q6__001`
Question Q6 (0,75 pt) : Indiquer la température de {P} après un temps très long. Montrer que l'énergie perdue est voisine de 12 kJ.
Corrigé (pour toi seulement) : Équilibre thermique : θ = θréfri = 4,0 °C. ΔU = Q = m·cY·(θréfri − θ0) = 0,19×2,5×10^3×(4,0 − 30) ≈ −1,2×10^4 J : le système perd environ 12 kJ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θfinale = 4,0 °C (équilibre thermique).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = m·cY·(θf − θ0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ −12 kJ, interprété comme une perte.
    → à la place, l'élève commet cette erreur : Signe non interprété ou résultat positif présenté comme un gain.

### Fiche `la-yaourtiere__Q7__000`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 = Q/Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q7__001`
Question Q7 (0,5 pt) : Calculer la durée Δt0 nécessaire pour transférer 12 kJ à la puissance Φ0.
Corrigé (pour toi seulement) : Δt0 = Q/Φ0 = 12×10^3/4,94 ≈ 2,4×10^3 s ≈ 40 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 = Q/Φ0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt0 ≈ 2,4×10^3 s (≈ 40 min).

### Fiche `la-yaourtiere__Q9__000`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__001`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).
    → à la place, l'élève commet cette erreur : Calcule τ = h·S/(m·cY).

---
## Exercice : Le cyclotron Arronax
Contexte et données : Cyclotron : ions H− accélérés entre deux plaques (zone accélératrice), émis en O sans vitesse initiale, axe Ox orienté dans le sens du mouvement. Données : m = 1,67×10^−27 kg ; q = −e = −1,6×10^−19 C ; d = 5,0 mm ; U = 65 kV ; E = U/d ; 1 eV = 1,60×10^−19 J ; g = 9,81 N/kg. À chaque passage entre les plaques, gain d'énergie cinétique 1,0×10^−14 J ; deux passages par tour ; énergie cinétique de sortie 70 MeV. Partie 2 : O (Z = 8), F (Z = 9) ; E = h·c/λ, h = 6,63×10^−34 J·s ; protons H(1,1) sur cible d'oxygène 18, avec production d'un neutron. Le fluor 18 se désintègre par radioactivité β+, photons d'énergie moyenne 511 keV ; domaine gamma pour λ < 10^−11 m environ. Examen : injection, 1 h d'attente, 30 min de clichés, sortie à 2 h. dN/dt = −λN ; t1/2 = ln2/λ. Lectures graphiques : t1/2 ≈ 6 500 s ; à t = 5 400 s, il reste 57 % des noyaux.

### Fiche `le-cyclotron-arronax__Q10__000`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = h·c/E avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^3 du keV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine gamma, d'où la gamma-caméra.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__001`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = h·c/E avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^3 du keV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine gamma, d'où la gamma-caméra.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (m ou pm) et chiffres significatifs cohérents.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `le-cyclotron-arronax__Q11__000`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `le-cyclotron-arronax__Q11__001`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-cyclotron-arronax__Q12__000`
Question Q12 (0,75 pt) : Définir puis déterminer graphiquement t1/2 du fluor 18.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux initialement présents se sont désintégrés (N = N0/2, soit 50 %). Lecture : t1/2 ≈ 6 500 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
    → à la place, l'élève commet cette erreur : « Moitié du temps de vie ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : lecture de l'abscisse pour N/N0 = 50 %.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 6 500 s.

### Fiche `le-cyclotron-arronax__Q12__001`
Question Q12 (0,75 pt) : Définir puis déterminer graphiquement t1/2 du fluor 18.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux initialement présents se sont désintégrés (N = N0/2, soit 50 %). Lecture : t1/2 ≈ 6 500 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : lecture de l'abscisse pour N/N0 = 50 %.
    → à la place, l'élève commet cette erreur : Lit l'abscisse pour 37 % (confusion avec τ).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 6 500 s.

### Fiche `le-cyclotron-arronax__Q13__000`
Question Q13 (0,5 pt) : Calculer la constante radioactive λ du fluor 18.
Corrigé (pour toi seulement) : λ = ln2/t1/2 = ln2/6 500 ≈ 1,07×10^−4 s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 1,1×10^−4.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité s^−1.
    → à la place, l'élève commet cette erreur : Unité en s.
