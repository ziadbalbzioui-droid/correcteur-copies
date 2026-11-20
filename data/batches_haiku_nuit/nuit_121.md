# Lot 121 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_121.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__004`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction affine de 1/λ.
    → à la place, l'élève commet cette erreur : Parle de proportionnalité.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine 0,51 ≈ ½.
    → à la place, l'élève commet cette erreur : Ne commente pas l'ordonnée à l'origine.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__005`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction affine de 1/λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine 0,51 ≈ ½.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__006`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction affine de 1/λ.
    → à la place, l'élève commet cette erreur : Parle de proportionnalité.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine 0,51 ≈ ½.
    → à la place, l'élève commet cette erreur : Ne commente pas l'ordonnée à l'origine.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__007`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction affine de 1/λ.
    → à la place, l'élève commet cette erreur : Parle de proportionnalité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine 0,51 ≈ ½.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__008`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction affine de 1/λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine 0,51 ≈ ½.
    → à la place, l'élève commet cette erreur : Ne commente pas l'ordonnée à l'origine.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__009`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction affine de 1/λ.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine 0,51 ≈ ½.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__010`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction affine de 1/λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine 0,51 ≈ ½.
    → à la place, l'élève commet cette erreur : Ne commente pas l'ordonnée à l'origine.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__011`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction affine de 1/λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine 0,51 ≈ ½.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__012`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction affine de 1/λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine 0,51 ≈ ½.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__013`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction affine de 1/λ.
    → à la place, l'élève commet cette erreur : Parle de proportionnalité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine 0,51 ≈ ½.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__014`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction affine de 1/λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine 0,51 ≈ ½.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__015`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction affine de 1/λ.
    → à la place, l'élève commet cette erreur : Parle de proportionnalité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine 0,51 ≈ ½.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__016`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction affine de 1/λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine 0,51 ≈ ½.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__017`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction affine de 1/λ.
    → à la place, l'élève commet cette erreur : Parle de proportionnalité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordonnée à l'origine 0,51 ≈ ½.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cohérent.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__002`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : pente = β·efilm.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : efilm ≈ 7,4 µm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Annonce 7,43 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__003`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : pente = β·efilm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Annonce 7,43 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__004`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : pente = β·efilm.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : efilm ≈ 7,4 µm.
    → à la place, l'élève commet cette erreur : Multiplie par β au lieu de diviser.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Annonce 7,43 m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 7,6 µm et avec les autres méthodes.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__005`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : pente = β·efilm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Annonce 7,43 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__006`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : pente = β·efilm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : efilm ≈ 7,4 µm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Annonce 7,43 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__007`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : pente = β·efilm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité cohérente (nm → µm).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 7,6 µm et avec les autres méthodes.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__008`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : pente = β·efilm.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Annonce 7,43 m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 7,6 µm et avec les autres méthodes.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__009`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : pente = β·efilm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité cohérente (nm → µm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__010`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : pente = β·efilm.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : efilm ≈ 7,4 µm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité cohérente (nm → µm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__011`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : pente = β·efilm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__012`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : pente = β·efilm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité cohérente (nm → µm).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 7,6 µm et avec les autres méthodes.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__013`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : pente = β·efilm.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Annonce 7,43 m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__014`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : pente = β·efilm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : efilm ≈ 7,4 µm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Annonce 7,43 m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 7,6 µm et avec les autres méthodes.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__015`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : pente = β·efilm.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité cohérente (nm → µm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__016`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : pente = β·efilm.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité cohérente (nm → µm).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 7,6 µm et avec les autres méthodes.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__017`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : pente = β·efilm.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : efilm ≈ 7,4 µm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité cohérente (nm → µm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__002`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise sous la forme demandée.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__003`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi des mailles.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm et i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__004`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__005`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__006`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm et i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__007`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm et i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__008`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__009`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__010`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm et i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise sous la forme demandée.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__011`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__012`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi des mailles.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__013`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__014`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise sous la forme demandée.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__015`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm et i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__016`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm et i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise sous la forme demandée.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__017`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm et i = C·duC/dt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__002`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Donne A = E sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = E.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__003`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Donne A = E sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = E.
    → à la place, l'élève commet cette erreur : A = E/τ.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__004`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__005`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.
