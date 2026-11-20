# Lot 007 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_007.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Analyse d'un comprimé d'aspirine
Contexte et données : Comprimé d'aspirine 500 mg saisi par les douanes. L'aspirine contient un groupe carboxyle (COOH) et un groupe ester (COO–C) sur un cycle benzénique. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; O–H alcool 3 200–3 400 ; C=O ester 1 700–1 740 ; C=O acide 1 680–1 710 (fines). Le spectre de l'échantillon présente une bande large entre 2 500 et 3 200 cm^−1 et des bandes fortes et fines vers 1 700 cm^−1. Solution S : comprimé dissous dans V = 500,0 mL ; Va = 20,0 mL titrés par la soude Cb = 1,00×10^−2 mol/L, préparée à partir de C0 = 5,00×10^−2 mol/L. Verrerie : fioles jaugées 50,0 / 100,0 / 200,0 mL ; pipettes jaugées 1,0 / 2,0 / 10,0 / 25,0 mL. Courbe pH-métrique : la méthode des tangentes donne VE ≈ 8,8 mL. Tolérance de la pharmacopée : ±15 % de la masse affichée ; M(aspirine) = 180,2 g/mol.

### Fiche `analyse-d-un-comprime__Q3__016`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
    → à la place, l'élève commet cette erreur : Facteur inversé (0,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette de 10,0 mL et fiole de 50,0 mL.
    → à la place, l'élève commet cette erreur : Pipette de 2,0 mL et fiole de 100,0 mL (facteur 50).

### Fiche `analyse-d-un-comprime__Q3__017`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q4__002`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__003`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__004`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits A− et H2O, équation équilibrée.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `analyse-d-un-comprime__Q4__005`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__006`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__007`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__008`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits A− et H2O, équation équilibrée.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.

### Fiche `analyse-d-un-comprime__Q4__009`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs AH et HO−.
    → à la place, l'élève commet cette erreur : Écrit A− + HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__010`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits A− et H2O, équation équilibrée.
    → à la place, l'élève commet cette erreur : Produit H3O+.

### Fiche `analyse-d-un-comprime__Q4__011`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits A− et H2O, équation équilibrée.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `analyse-d-un-comprime__Q4__012`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__013`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits A− et H2O, équation équilibrée.
    → à la place, l'élève commet cette erreur : Produit H3O+.

### Fiche `analyse-d-un-comprime__Q4__014`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__015`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__016`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__017`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits A− et H2O, équation équilibrée.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `analyse-d-un-comprime__Q5__002`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__003`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).
    → à la place, l'élève commet cette erreur : « Quand le pH vaut 7 ».

### Fiche `analyse-d-un-comprime__Q5__004`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__005`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__006`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__007`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).
    → à la place, l'élève commet cette erreur : « Quand les volumes sont égaux ».

### Fiche `analyse-d-un-comprime__Q5__008`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__009`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__010`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__011`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__012`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).
    → à la place, l'élève commet cette erreur : « Quand les volumes sont égaux ».

### Fiche `analyse-d-un-comprime__Q5__013`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__014`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `analyse-d-un-comprime__Q5__015`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).
    → à la place, l'élève commet cette erreur : « Quand les volumes sont égaux ».

### Fiche `analyse-d-un-comprime__Q5__016`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__017`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `analyse-d-un-comprime__Q6__002`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__003`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `analyse-d-un-comprime__Q6__004`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__005`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Aucune méthode indiquée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__006`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__007`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Aucune méthode indiquée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `analyse-d-un-comprime__Q6__008`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Aucune méthode indiquée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `analyse-d-un-comprime__Q6__009`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__010`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Aucune méthode indiquée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `analyse-d-un-comprime__Q6__011`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__012`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__013`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `analyse-d-un-comprime__Q6__014`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__015`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Aucune méthode indiquée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__016`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `analyse-d-un-comprime__Q6__017`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
