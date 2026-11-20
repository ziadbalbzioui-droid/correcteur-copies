# Lot 071 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_071.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La lessive de cendre
Contexte et données : Couples H2CO3/HCO3− ; HCO3−/CO3^2− ; H3O+/H2O ; H2O/HO−. M(K2CO3) = 138,0 g/mol ; Ke = 1,0×10^−14, pKe = 14,0. Solution S : m = 3,0 g de K2CO3 dissous dans 100,0 mL (K2CO3 → 2K+ + CO3^2−) ; pH(S) = 11,8. Titrage : solution S0 de lessive diluée 10 fois (S1) ; V1 = 10,0 mL de S1 titrés par HCl à cA = 5,00×10^−3 mol/L ; équation support CO3^2− + 2H3O+ → H2CO3 + 2H2O ; Veq = 17,0 mL. Étiquette d'une lessive commerciale (5 kg de linge) : eau dure → entre 6,0×10^−3 et 1,0×10^−2 mol d'espèces basiques, soit 50 à 150 mL de lessive commerciale. L'eau est dure.

### Fiche `la-lessive-de-cendre__Q2__016`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.

### Fiche `la-lessive-de-cendre__Q2__017`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.

### Fiche `la-lessive-de-cendre__Q3__002`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Produit H3O+ au lieu de HO−.

### Fiche `la-lessive-de-cendre__Q3__003`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__004`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Équation non équilibrée en charges.

### Fiche `la-lessive-de-cendre__Q3__005`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__006`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.

### Fiche `la-lessive-de-cendre__Q3__007`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Produit H3O+ au lieu de HO−.

### Fiche `la-lessive-de-cendre__Q3__008`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Équation non équilibrée en charges.

### Fiche `la-lessive-de-cendre__Q3__009`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__010`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `la-lessive-de-cendre__Q3__011`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__012`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__013`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__014`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__015`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__016`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q3__017`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction entre CO3^2− et H2O.
Corrigé (pour toi seulement) : CO3^2−(aq) + H2O(ℓ) ⇄ HCO3−(aq) + HO−(aq).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.

### Fiche `la-lessive-de-cendre__Q4__002`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q4__003`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de signe dans l'exposant.

### Fiche `la-lessive-de-cendre__Q4__004`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
    → à la place, l'élève commet cette erreur : Calcule [HO−] = 10^−11,8.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de signe dans l'exposant.

### Fiche `la-lessive-de-cendre__Q4__005`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
    → à la place, l'élève commet cette erreur : Calcule [HO−] = 10^−11,8.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q4__006`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q4__007`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q4__008`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q4__009`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q4__010`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
    → à la place, l'élève commet cette erreur : Calcule [HO−] = 10^−11,8.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `la-lessive-de-cendre__Q4__011`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de signe dans l'exposant.

### Fiche `la-lessive-de-cendre__Q4__012`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
    → à la place, l'élève commet cette erreur : Calcule [HO−] = 10^−11,8.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-lessive-de-cendre__Q4__013`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q4__014`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q4__015`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de signe dans l'exposant.

### Fiche `la-lessive-de-cendre__Q4__016`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,3×10^−3 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de signe dans l'exposant.

### Fiche `la-lessive-de-cendre__Q4__017`
Question Q4 (0,5 pt) : En déduire la concentration en ions HO− dans S (pH = 11,8).
Corrigé (pour toi seulement) : [HO−] = Ke/[H3O+] = 10^−14/10^−11,8 ≈ 6,3×10^−3 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HO−] = Ke/10^(−pH) (ou 10^(pH − pKe)).
    → à la place, l'élève commet cette erreur : Calcule [HO−] = 10^−11,8.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,3×10^−3 mol/L.

### Fiche `la-lessive-de-cendre__Q5__002`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : [HO−] ≪ C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__003`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : [HO−] ≪ C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction non totale, donc base faible.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-lessive-de-cendre__Q5__004`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : [HO−] ≪ C.
    → à la place, l'élève commet cette erreur : Pas de comparaison chiffrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction non totale, donc base faible.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-lessive-de-cendre__Q5__005`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : [HO−] ≪ C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction non totale, donc base faible.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `la-lessive-de-cendre__Q5__006`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : [HO−] ≪ C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction non totale, donc base faible.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-lessive-de-cendre__Q5__007`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : [HO−] ≪ C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__008`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : [HO−] ≪ C.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__009`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : [HO−] ≪ C.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__010`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : [HO−] ≪ C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__011`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : [HO−] ≪ C.
    → à la place, l'élève commet cette erreur : Pas de comparaison chiffrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__012`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : [HO−] ≪ C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__013`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : [HO−] ≪ C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__014`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : [HO−] ≪ C.
    → à la place, l'élève commet cette erreur : Pas de comparaison chiffrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__015`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : [HO−] ≪ C.
    → à la place, l'élève commet cette erreur : Pas de comparaison chiffrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction non totale, donc base faible.
    → à la place, l'élève commet cette erreur : Conclut base forte car le pH est élevé.

### Fiche `la-lessive-de-cendre__Q5__016`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : [HO−] ≪ C.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.

### Fiche `la-lessive-de-cendre__Q5__017`
Question Q5 (0,5 pt) : Comparer [HO−] à la concentration apportée en carbonate ; en déduire que l'ion carbonate est une base faible.
Corrigé (pour toi seulement) : [HO−] ≈ 6,3×10^−3 mol/L ≪ C = 0,22 mol/L. Si la réaction était totale, on aurait [HO−] = C : la réaction est limitée, l'ion carbonate est une base faible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : [HO−] ≪ C.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction non totale, donc base faible.
