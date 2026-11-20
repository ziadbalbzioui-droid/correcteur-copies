# Lot 124 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_124.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Mesure de l'épaisseur d'un film alimentaire
Contexte et données : Condensateur plan : C = ε0·εr·S/e, ε0 = 8,85×10^−12 F/m ; εr(film) = 2,3 ; εr(air) = 1,0 ; épaisseur de référence du film 7,6 µm ; compatibilité |x − xref|/u(x). Armatures en aluminium de 21 cm × 28 cm séparées par une couche de film. Circuit : R = 1,00 kΩ, E = 4,9 V, interrupteur fermé à t = 0. Figure 3 : uC croît vers 4,9 V et vaut 3,1 V à t ≈ 70 µs. Valeur moyenne mesurée : C = 69,8 nF ; u(efilm) = 1,0 µm. Modèle avec couche d'air : C' = ε0·S/(eair/εr,air + efilm/εr,film). Pesée : rouleau de 29 cm × 30 m, ρfilm = 1,25×10^3 kg/m³, mfilm = 70,56 g. Interférométrie : ordre p = δ/λ ; relation 1 : p = β·efilm/λ + ½ ; figure 6b : spectre de la lumière captée présentant des maxima d'intensité ; figure 7 : p en fonction de 1/λ, droite modélisée par p = 22 443×(1/λ) + 0,51 (λ en nm) ; β = 3,02.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__010`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,film·S/efilm.
    → à la place, l'élève commet cette erreur : Simplification algébrique fausse.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__011`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas eair = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas efilm = 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,air·S/eair.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__012`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas eair = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,film·S/efilm.
    → à la place, l'élève commet cette erreur : Simplification algébrique fausse.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,air·S/eair.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__013`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas eair = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,film·S/efilm.
    → à la place, l'élève commet cette erreur : Simplification algébrique fausse.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas efilm = 0.
    → à la place, l'élève commet cette erreur : Ne traite qu'un seul cas limite.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,air·S/eair.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__014`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,film·S/efilm.
    → à la place, l'élève commet cette erreur : Simplification algébrique fausse.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__015`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__016`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas eair = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas efilm = 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__017`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,film·S/efilm.
    → à la place, l'élève commet cette erreur : Simplification algébrique fausse.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__002`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (non négligeable).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__003`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (non négligeable).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__004`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__005`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement de eair.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (non négligeable).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__006`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ε0·S/C' ≈ 7,5×10^−6 m.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : eair ≈ 4,2 µm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__007`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement de eair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : eair ≈ 4,2 µm.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__008`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ε0·S/C' ≈ 7,5×10^−6 m.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (non négligeable).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__009`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (non négligeable).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__010`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__011`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ε0·S/C' ≈ 7,5×10^−6 m.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : eair ≈ 4,2 µm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__012`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (non négligeable).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__013`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement de eair.
    → à la place, l'élève commet cette erreur : Oublie de diviser efilm par εr,film.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : eair ≈ 4,2 µm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__014`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__015`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement de eair.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : eair ≈ 4,2 µm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__016`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ε0·S/C' ≈ 7,5×10^−6 m.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : eair ≈ 4,2 µm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__017`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement de eair.
    → à la place, l'élève commet cette erreur : Oublie de diviser efilm par εr,film.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ε0·S/C' ≈ 7,5×10^−6 m.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

---
## Exercice : Mostiglass, le vitrage moustiquaire rafraîchissant
Contexte et données : Vitrage perforé de fentes. Partie 1, diffraction par une fente de largeur ℓ : D = 3,00 m (u(D) = 0,01 m), λ = 650 nm, largeur de la tache centrale d = 6,0 mm (u(d) = 0,5 mm) ; θ = demi-angle de la tache centrale. Compatibilité : quotient |x − xref|/u(x) ; u(ℓ) = ℓ·√((u(d)/d)² + (u(D)/D)²) ; valeur de référence ℓ = 0,55 mm. Partie 2, effet Venturi : tunnel d'air chaud. Figure 5a (sans Mostiglass) : en régime permanent, T1 ≈ T2. Figure 5b (avec Mostiglass) : T1 ≈ 32 °C, T2 ≈ 27 °C. Données : v1 = 2,0 m/s ; ρair = 1,2 kg/m³ ; section du tunnel S0 = 4,0×10^−2 m² ; SA = 1,8×10^−3 m² (entrée des fentes) ; SB = 0,95×10^−3 m² (sortie) ; Dv = v·S ; Bernoulli horizontal : ½ρvA² + pA = ½ρvB² + pB ; T(K) = T(°C) + 273 ; ΔT/T = Δp/p avec T = température d'entrée en K et pA = 1,01×10^5 Pa.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__002`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__003`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__004`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__005`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__006`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__007`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).
    → à la place, l'élève commet cette erreur : Dit que l'ouverture doit être très grande devant λ.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__008`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__009`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__010`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__011`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__012`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).
    → à la place, l'élève commet cette erreur : Répond « il faut un laser ».

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__013`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).
    → à la place, l'élève commet cette erreur : Répond « il faut un laser ».

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__014`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__015`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__016`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__017`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__002`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ en radians (ou les unités de λ et ℓ précisées).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__003`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ en radians (ou les unités de λ et ℓ précisées).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__004`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ en radians (ou les unités de λ et ℓ précisées).
    → à la place, l'élève commet cette erreur : θ exprimé en degrés.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__005`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ en radians (ou les unités de λ et ℓ précisées).
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__006`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ en radians (ou les unités de λ et ℓ précisées).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__007`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ = λ/ℓ.
    → à la place, l'élève commet cette erreur : θ = ℓ/λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ en radians (ou les unités de λ et ℓ précisées).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__008`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ = λ/ℓ.
    → à la place, l'élève commet cette erreur : θ = ℓ/λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ en radians (ou les unités de λ et ℓ précisées).
    → à la place, l'élève commet cette erreur : θ exprimé en degrés.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__009`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ en radians (ou les unités de λ et ℓ précisées).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__010`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ = λ/ℓ.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ en radians (ou les unités de λ et ℓ précisées).
    → à la place, l'élève commet cette erreur : θ exprimé en degrés.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__011`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ = λ/ℓ.
    → à la place, l'élève commet cette erreur : θ = ℓ/λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ en radians (ou les unités de λ et ℓ précisées).
    → à la place, l'élève commet cette erreur : θ exprimé en degrés.
