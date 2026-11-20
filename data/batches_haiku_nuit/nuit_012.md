# Lot 012 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_012.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Bilan thermique d'un avion en altitude de croisière
Contexte et données : Fuselage modélisé par un cylindre creux : L = 60 m ; r = 2,8 m ; V(air) = 1,4×10^3 m³ ; e = 0,30 m ; λ = 0,030 W·m^−1·K^−1 ; Tint = 20 °C ; Text = −53 °C ; capacité thermique de l'habitacle C = 1,9×10^6 J/K ; cair = 1,0×10^3 J·kg^−1·K^−1 ; ρair = 1,3 kg/m³ ; Rth = e/(2π·λ·r·L) ; ΔT = Rth·Φ. Transferts aux extrémités négligés, régime permanent. Les passagers fournissent Ppass = 14 kW à l'air de l'habitacle ; PCVC = puissance apportée par le dispositif de chauffage, ventilation et climatisation.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__010`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT = 73 K (signe correct).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ ≈ 7,7 kW.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__011`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT = 73 K (signe correct).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ ≈ 7,7 kW.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__012`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT = 73 K (signe correct).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ ≈ 7,7 kW.
    → à la place, l'élève commet cette erreur : Oublie le 2π.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__013`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT = 73 K (signe correct).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ ≈ 7,7 kW.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__014`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT = 73 K (signe correct).
    → à la place, l'élève commet cette erreur : Prend ΔT = 20 − 53 = −33.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ ≈ 7,7 kW.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__015`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT = 73 K (signe correct).
    → à la place, l'élève commet cette erreur : Prend ΔT = 20 − 53 = −33.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ ≈ 7,7 kW.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__016`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT = 73 K (signe correct).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ ≈ 7,7 kW.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__017`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT = 73 K (signe correct).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ ≈ 7,7 kW.
    → à la place, l'élève commet cette erreur : Oublie le 2π.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__002`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cair = ρair·V·cair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__003`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cair = ρair·V·cair.
    → à la place, l'élève commet cette erreur : Cair = cair·V/ρair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__004`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cair = ρair·V·cair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec C (légèrement inférieure, explication).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__005`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cair = ρair·V·cair.
    → à la place, l'élève commet cette erreur : Cair = cair·V/ρair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__006`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cair = ρair·V·cair.
    → à la place, l'élève commet cette erreur : Cair = cair·V/ρair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__007`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cair = ρair·V·cair.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__008`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cair = ρair·V·cair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__009`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cair = ρair·V·cair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__010`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cair = ρair·V·cair.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec C (légèrement inférieure, explication).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__011`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cair = ρair·V·cair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec C (légèrement inférieure, explication).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__012`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cair = ρair·V·cair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__013`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cair = ρair·V·cair.
    → à la place, l'élève commet cette erreur : Cair = cair·V/ρair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec C (légèrement inférieure, explication).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__014`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cair = ρair·V·cair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__015`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cair = ρair·V·cair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__016`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cair = ρair·V·cair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8×10^6 J/K.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__017`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cair = ρair·V·cair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__002`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ ΔU = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__003`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ ΔU = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__004`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ ΔU = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__005`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe ΔU = W + Q avec W = 0.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ ΔU = 0.
    → à la place, l'élève commet cette erreur : Écrit ΔU = Q ≠ 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__006`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ ΔU = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC = Φcond − Ppass.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__007`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ ΔU = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC = Φcond − Ppass.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__008`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe ΔU = W + Q avec W = 0.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ ΔU = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bilan des puissances avec les bons signes (Φcond cédé).
    → à la place, l'élève commet cette erreur : Compte Φcond comme reçu.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC = Φcond − Ppass.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__009`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ ΔU = 0.
    → à la place, l'élève commet cette erreur : Écrit ΔU = Q ≠ 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__010`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ ΔU = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bilan des puissances avec les bons signes (Φcond cédé).
    → à la place, l'élève commet cette erreur : Compte Φcond comme reçu.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__011`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ ΔU = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__012`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe ΔU = W + Q avec W = 0.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ ΔU = 0.
    → à la place, l'élève commet cette erreur : Écrit ΔU = Q ≠ 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bilan des puissances avec les bons signes (Φcond cédé).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__013`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ ΔU = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__014`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe ΔU = W + Q avec W = 0.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ ΔU = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bilan des puissances avec les bons signes (Φcond cédé).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC = Φcond − Ppass.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__015`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ ΔU = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__016`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ ΔU = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bilan des puissances avec les bons signes (Φcond cédé).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC = Φcond − Ppass.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__017`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ ΔU = 0.
    → à la place, l'élève commet cette erreur : Écrit ΔU = Q ≠ 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bilan des puissances avec les bons signes (Φcond cédé).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__002`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe négatif.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__003`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC ≈ −6,3 kW.
    → à la place, l'élève commet cette erreur : Calcule Ppass − Φcond = +6,3 kW puis conclut chauffage.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe négatif.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Climatisation.
    → à la place, l'élève commet cette erreur : Conclut chauffage.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kW (ou W).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__004`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe négatif.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__005`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe négatif.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kW (ou W).
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__006`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe négatif.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Climatisation.
    → à la place, l'élève commet cette erreur : Conclut chauffage.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__007`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe négatif.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Climatisation.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kW (ou W).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__008`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe négatif.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__009`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe négatif.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__010`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC ≈ −6,3 kW.
    → à la place, l'élève commet cette erreur : Calcule Ppass − Φcond = +6,3 kW puis conclut chauffage.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe négatif.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Climatisation.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__011`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC ≈ −6,3 kW.
    → à la place, l'élève commet cette erreur : Calcule Ppass − Φcond = +6,3 kW puis conclut chauffage.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe négatif.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Climatisation.
    → à la place, l'élève commet cette erreur : Conclut chauffage.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kW (ou W).
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
