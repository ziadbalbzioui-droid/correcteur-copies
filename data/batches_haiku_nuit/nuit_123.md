# Lot 123 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_123.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__008`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__009`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__010`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__011`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__012`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__013`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__014`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__015`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 70 nF (conversions µs et kΩ).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__016`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 70 nF (conversions µs et kΩ).
    → à la place, l'élève commet cette erreur : Oublie la conversion kΩ → Ω.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__017`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__002`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 17 µm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__003`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = ε0·εr·S/C.
    → à la place, l'élève commet cette erreur : Oublie εr.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S en m² (0,21×0,28) et C en F.
    → à la place, l'élève commet cette erreur : Surface en cm².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__004`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S en m² (0,21×0,28) et C en F.
    → à la place, l'élève commet cette erreur : Surface en cm².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__005`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = ε0·εr·S/C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__006`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__007`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = ε0·εr·S/C.
    → à la place, l'élève commet cette erreur : Oublie εr.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S en m² (0,21×0,28) et C en F.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 17 µm.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__008`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 17 µm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__009`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S en m² (0,21×0,28) et C en F.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__010`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S en m² (0,21×0,28) et C en F.
    → à la place, l'élève commet cette erreur : Surface en cm².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 17 µm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__011`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__012`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S en m² (0,21×0,28) et C en F.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 17 µm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__013`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = ε0·εr·S/C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__014`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__015`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 17 µm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__016`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 17 µm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__017`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = ε0·εr·S/C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__002`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Désaccord.
    → à la place, l'élève commet cette erreur : Conclut à l'accord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__003`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Désaccord.
    → à la place, l'élève commet cette erreur : Conclut à l'accord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__004`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 9.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__005`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__006`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__007`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 9.
    → à la place, l'élève commet cette erreur : Mélange m et µm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Désaccord.
    → à la place, l'élève commet cette erreur : Conclut à l'accord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__008`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__009`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__010`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__011`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Désaccord.
    → à la place, l'élève commet cette erreur : Conclut à l'accord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__012`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__013`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__014`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__015`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__016`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 9.
    → à la place, l'élève commet cette erreur : Mélange m et µm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__017`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 9.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__002`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__003`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,air·S/eair.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__004`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas efilm = 0.
    → à la place, l'élève commet cette erreur : Ne traite qu'un seul cas limite.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__005`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__006`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__007`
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

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__008`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,air·S/eair.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__009`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas efilm = 0.
    → à la place, l'élève commet cette erreur : Ne traite qu'un seul cas limite.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,air·S/eair.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
