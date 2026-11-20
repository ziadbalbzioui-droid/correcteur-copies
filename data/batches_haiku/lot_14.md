# Lot 14 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_14.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Mostiglass, le vitrage moustiquaire rafraîchissant
Contexte et données : Vitrage perforé de fentes. Partie 1, diffraction par une fente de largeur ℓ : D = 3,00 m (u(D) = 0,01 m), λ = 650 nm, largeur de la tache centrale d = 6,0 mm (u(d) = 0,5 mm) ; θ = demi-angle de la tache centrale. Compatibilité : quotient |x − xref|/u(x) ; u(ℓ) = ℓ·√((u(d)/d)² + (u(D)/D)²) ; valeur de référence ℓ = 0,55 mm. Partie 2, effet Venturi : tunnel d'air chaud. Figure 5a (sans Mostiglass) : en régime permanent, T1 ≈ T2. Figure 5b (avec Mostiglass) : T1 ≈ 32 °C, T2 ≈ 27 °C. Données : v1 = 2,0 m/s ; ρair = 1,2 kg/m³ ; section du tunnel S0 = 4,0×10^−2 m² ; SA = 1,8×10^−3 m² (entrée des fentes) ; SB = 0,95×10^−3 m² (sortie) ; Dv = v·S ; Bernoulli horizontal : ½ρvA² + pA = ½ρvB² + pB ; T(K) = T(°C) + 273 ; ΔT/T = Δp/p avec T = température d'entrée en K et pA = 1,01×10^5 Pa.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__001`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__000`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA ≈ 44 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB ≈ 84 m/s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__001`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S0 = vA·SA = vB·SB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__000`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__001`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp = ½ρ(vA² − vB²).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
    → à la place, l'élève commet cette erreur : Signe positif, conclut à une hausse de pression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 5 °C et critique des hypothèses.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec l'expérience.

---
## Exercice : Mouvement sur un plan incliné
Contexte et données : Mobile sur un plan incliné à θ = 30°, mouvement rectiligne selon Ox (axe le long du plan), référentiel terrestre galiléen, départ de O sans vitesse ; frottements non pris en compte dans le modèle. m = 0,275 kg ; g = 9,80 m/s². Modèle : ax = 4,92 m/s², ay = 0 ; vx = ax·t ; x = ½·ax·t². Mesures : figure 3a, x(0,3 s) ≈ 0,18 m ; figure 3b, v(t) est une droite passant par l'origine, avec v ≈ 1,9 m/s à t = 0,40 s.

### Fiche `mouvement-sur-un-plan-incline__Q2__000`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΣF = m·a (vecteurs).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__001`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΣF = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit ΣF = m·v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : référentiel galiléen.
    → à la place, l'élève commet cette erreur : Oublie le référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q3__000`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Résultante portée par Ox.

### Fiche `mouvement-sur-un-plan-incline__Q3__001`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Résultante portée par Ox.
    → à la place, l'élève commet cette erreur : Conclut que la résultante est verticale.

### Fiche `mouvement-sur-un-plan-incline__Q4__000`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q4__001`
Question Q4 (0,5 pt) : Calculer x à t = 0,3 s avec la modélisation.
Corrigé (pour toi seulement) : x = ½×4,92×0,3² ≈ 0,22 m.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,22 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.

### Fiche `mouvement-sur-un-plan-incline__Q5__000`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,22 m.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur mesurée plus petite que le modèle.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q5__001`
Question Q5 (1 pt) : Déterminer graphiquement la position à t = 0,3 s et commenter l'écart avec Q4.
Corrigé (pour toi seulement) : Lecture : x(0,3 s) ≈ 0,18 m < 0,22 m : le modèle surestime, les frottements ne sont pas négligeables.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : x ≈ 0,18 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,22 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur mesurée plus petite que le modèle.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements négligés.

### Fiche `mouvement-sur-un-plan-incline__Q6__000`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = coefficient directeur de v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a ≈ 4,8 m/s².

### Fiche `mouvement-sur-un-plan-incline__Q6__001`
Question Q6 (0,75 pt) : Déterminer graphiquement l'accélération avec la figure 3b.
Corrigé (pour toi seulement) : a = dv/dt = coefficient directeur de la droite v(t) : a ≈ 1,9/0,40 ≈ 4,8 m/s².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = coefficient directeur de v(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture de deux points de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a ≈ 4,8 m/s².
    → à la place, l'élève commet cette erreur : Unité m/s.

### Fiche `mouvement-sur-un-plan-incline__Q7__000`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 4,8 vs 4,92.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas exactement la même valeur.
    → à la place, l'élève commet cette erreur : Affirme que c'est exactement la même valeur.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements.
    → à la place, l'élève commet cette erreur : Explique par la masse du mobile.

### Fiche `mouvement-sur-un-plan-incline__Q7__001`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas exactement la même valeur.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

---
## Exercice : Ne jamais mélanger eau de Javel et acide
Contexte et données : Eau de Javel : pH entre 11,5 et 12,5 ; couple HClO/ClO−, pKA = 7,5 ; C0(ClO−) = 0,40 mol/L. Mélange de 1 L d'eau de Javel et de 1 L d'acide chlorhydrique : solution Sm de pH ≈ 0. Couples HClO/Cl2 (HClO oxydant) et Cl2/Cl− (Cl− réducteur). Réaction : Cl− + HClO + H3O+ ⇄ Cl2(g) + 2H2O, supposée totale, HClO limitant (0,40 mol). Vm(Cl2) = 24 L/mol à 20 °C sous 1 atm. Acide chlorhydrique commercial : M(HCl) = 36,5 g/mol, w = 23 %, ρ = 1 120,0 g/L. Titrage : solution S = acide commercial dilué 500 fois (1,0 L) ; VS = 20,0 mL titrés par la soude Cb = 2,0×10^−2 mol/L ; document 2 : maximum de dpH/dVb à Véq = 14,0 mL. Dégradation de l'eau de Javel : 2ClO− + 2H2O → 2Cl− + O2 + 2H2O ; « à conserver au frais ». Document 3 : C(ClO−) décroît depuis 0,40 mol/L ; à 30 °C, C = 0,20 mol/L au bout d'environ 100 jours ; la décroissance est plus rapide à 35 °C et plus lente à 20 °C ; à 20 °C, après 540 jours, C ≈ 0,05 mol/L. La bouteille de l'étudiant était ouverte depuis 18 mois à 20 °C.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__000`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__001`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__000`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prélève à l'éprouvette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 1 L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge, homogénéiser.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__001`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prélève à l'éprouvette.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 1 L.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge, homogénéiser.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__000`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq = 14,0 mL.
    → à la place, l'élève commet cette erreur : Lit Véq au pH = 7 de façon imprécise.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__001`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 500.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA ≈ 7,0 mol/L : conforme à Q8.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__000`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (x = xf/2).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__001`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (x = xf/2).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__000`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des t1/2 des trois courbes.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__001`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des t1/2 des trois courbes.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus la température est élevée, plus la réaction est rapide.
    → à la place, l'élève commet cette erreur : Conclusion inversée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__000`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Basse température : dégradation ralentie.
    → à la place, l'élève commet cette erreur : Invoque l'évaporation du produit.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__001`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__000`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Pas de lien avec la quantité de Cl2.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__001`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__000`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO à gauche, ClO− à droite.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__001`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO à gauche, ClO− à droite.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__001`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__000`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__001`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison pH ≪ pKA.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO largement majoritaire.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__000`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cl2 + 2e− = 2Cl−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2 devant HClO.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__001`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de Cl, O, H dans la demi-équation de HClO.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).
    → à la place, l'élève commet cette erreur : Électrons du mauvais côté.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__000`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__000`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Divise par 2 (0,20 mol).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Cl2) = 0,40 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__001`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__000`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__000`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de HCl dans 1 L = w·ρ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = w·ρ/M.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__001`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de HCl dans 1 L = w·ρ.
    → à la place, l'élève commet cette erreur : Utilise w = 23 au lieu de 0,23.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = w·ρ/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q9__000`
Question Q9 (0,25 pt) : Écrire l'équation support du titrage.
Corrigé (pour toi seulement) : H3O+ + HO− → 2H2O.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H3O+ + HO− → 2H2O.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q9__001`
Question Q9 (0,25 pt) : Écrire l'équation support du titrage.
Corrigé (pour toi seulement) : H3O+ + HO− → 2H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ + HO− → 2H2O.
    → à la place, l'élève commet cette erreur : Fait réagir Cl−.

---
## Exercice : Performances des bolomètres de Planck
Contexte et données : Fond diffus cosmologique (CMB) de température TCMB = 2,725 K ; bolomètre sensible à f0 = 217 GHz ; c = 3,00×10^8 m/s. Domaines : infrarouge de 0,8 µm à 1 mm (le tableau écrit « 0,8 à 1 mm ») ; micro-ondes de 1 à 300 mm ; radio de 0,1 à 1 km. P = σ·T^4·S, σ = 5,67×10^−8 W·m^−2·K^−4 ; SCMB = 9,93×10^−8 m² ; un filtre sélectionne 25,2 % de la puissance. Psyst = −(T − T0)/Rth, puissance reçue par un système à la température T en contact avec un thermostat à T0. Partie sensible à la température T, thermostat plus froid à TT. Équation : dT/dt + T/(Rcontact·Cbolo) = PCMB/Cbolo + TT/(Rcontact·Cbolo). TT = 0,100 K ; Rcontact = 3,75×10^9 K/W ; Cbolo = 0,40×10^−12 J/K ; 1 W = 1 J/s. Solution : T(t) = TT + T1·(1 − e^(−t/τ)). Mesure fiable après 5τ ; chaque zone du ciel est balayée pendant 14 ms.

### Fiche `performances-des-bolometres-de-planck__Q1__000`
Question Q1 (0,5 pt) : Calculer la longueur d'onde λ0 associée à f0 et nommer le domaine du spectre.
Corrigé (pour toi seulement) : λ0 = c/f0 = 3,00×10^8/217×10^9 ≈ 1,38×10^−3 m = 1,38 mm : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ0 ≈ 1,38 mm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.

### Fiche `performances-des-bolometres-de-planck__Q1__001`
Question Q1 (0,5 pt) : Calculer la longueur d'onde λ0 associée à f0 et nommer le domaine du spectre.
Corrigé (pour toi seulement) : λ0 = c/f0 = 3,00×10^8/217×10^9 ≈ 1,38×10^−3 m = 1,38 mm : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ0 ≈ 1,38 mm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine des micro-ondes.

### Fiche `performances-des-bolometres-de-planck__Q2__000`
Question Q2 (0,5 pt) : Montrer que la puissance reçue à travers le filtre vaut PCMB = 7,82×10^−14 W.
Corrigé (pour toi seulement) : PCMB = 0,252×σ·T^4·S = 0,252×5,67×10^−8×2,725^4×9,93×10^−8 ≈ 7,82×10^−14 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCMB = 0,252·σ·T^4·S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,82×10^−14 W.
    → à la place, l'élève commet cette erreur : T au carré au lieu de la puissance 4.

### Fiche `performances-des-bolometres-de-planck__Q2__001`
Question Q2 (0,5 pt) : Montrer que la puissance reçue à travers le filtre vaut PCMB = 7,82×10^−14 W.
Corrigé (pour toi seulement) : PCMB = 0,252×σ·T^4·S = 0,252×5,67×10^−8×2,725^4×9,93×10^−8 ≈ 7,82×10^−14 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCMB = 0,252·σ·T^4·S.
    → à la place, l'élève commet cette erreur : Oublie le facteur 0,252.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,82×10^−14 W.
    → à la place, l'élève commet cette erreur : T au carré au lieu de la puissance 4.
