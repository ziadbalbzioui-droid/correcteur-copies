# Lot 122 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_122.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__006`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Donne A = E sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__007`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__008`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__009`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Donne A = E sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__010`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__011`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = E.
    → à la place, l'élève commet cette erreur : A = E/τ.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__012`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__013`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__014`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__015`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = E.
    → à la place, l'élève commet cette erreur : A = E/τ.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__016`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__017`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Donne A = E sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = E.
    → à la place, l'élève commet cette erreur : A = E/τ.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__002`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__003`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = E(1 − e^−1).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__004`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__005`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__006`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,63·E.
    → à la place, l'élève commet cette erreur : 0,37·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__007`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__008`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = E(1 − e^−1).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,63·E.
    → à la place, l'élève commet cette erreur : 0,37·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__009`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__010`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__011`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__012`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = E(1 − e^−1).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__013`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = E(1 − e^−1).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,63·E.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__014`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__015`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = E(1 − e^−1).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,63·E.
    → à la place, l'élève commet cette erreur : 0,37·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__016`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__017`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__002`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) ≈ 3,1 V.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : abscisse du point d'ordonnée 3,1 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__003`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Utilise 0,37×E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : abscisse du point d'ordonnée 3,1 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__004`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : abscisse du point d'ordonnée 3,1 V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.
    → à la place, l'élève commet cette erreur : Lit le temps où uC atteint E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__005`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) ≈ 3,1 V.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.
    → à la place, l'élève commet cette erreur : Lit le temps où uC atteint E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__006`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__007`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Utilise 0,37×E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__008`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__009`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) ≈ 3,1 V.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__010`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) ≈ 3,1 V.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : abscisse du point d'ordonnée 3,1 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__011`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Utilise 0,37×E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : abscisse du point d'ordonnée 3,1 V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.
    → à la place, l'élève commet cette erreur : Lit le temps où uC atteint E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__012`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__013`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Utilise 0,37×E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.
    → à la place, l'élève commet cette erreur : Lit le temps où uC atteint E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__014`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) ≈ 3,1 V.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : abscisse du point d'ordonnée 3,1 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__015`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Utilise 0,37×E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__016`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) ≈ 3,1 V.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__017`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Utilise 0,37×E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : abscisse du point d'ordonnée 3,1 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__002`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__003`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 70 nF (conversions µs et kΩ).
    → à la place, l'élève commet cette erreur : Oublie la conversion kΩ → Ω.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__004`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__005`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R.
    → à la place, l'élève commet cette erreur : C = R·τ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 70 nF (conversions µs et kΩ).
    → à la place, l'élève commet cette erreur : Oublie la conversion kΩ → Ω.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__006`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__007`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).
