# Lot 133 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_133.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Ne jamais mélanger eau de Javel et acide
Contexte et données : Eau de Javel : pH entre 11,5 et 12,5 ; couple HClO/ClO−, pKA = 7,5 ; C0(ClO−) = 0,40 mol/L. Mélange de 1 L d'eau de Javel et de 1 L d'acide chlorhydrique : solution Sm de pH ≈ 0. Couples HClO/Cl2 (HClO oxydant) et Cl2/Cl− (Cl− réducteur). Réaction : Cl− + HClO + H3O+ ⇄ Cl2(g) + 2H2O, supposée totale, HClO limitant (0,40 mol). Vm(Cl2) = 24 L/mol à 20 °C sous 1 atm. Acide chlorhydrique commercial : M(HCl) = 36,5 g/mol, w = 23 %, ρ = 1 120,0 g/L. Titrage : solution S = acide commercial dilué 500 fois (1,0 L) ; VS = 20,0 mL titrés par la soude Cb = 2,0×10^−2 mol/L ; document 2 : maximum de dpH/dVb à Véq = 14,0 mL. Dégradation de l'eau de Javel : 2ClO− + 2H2O → 2Cl− + O2 + 2H2O ; « à conserver au frais ». Document 3 : C(ClO−) décroît depuis 0,40 mol/L ; à 30 °C, C = 0,20 mol/L au bout d'environ 100 jours ; la décroissance est plus rapide à 35 °C et plus lente à 20 °C ; à 20 °C, après 540 jours, C ≈ 0,05 mol/L. La bouteille de l'étudiant était ouverte depuis 18 mois à 20 °C.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__012`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Additionne sans éliminer les électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__013`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec élimination des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Simplification jusqu'à l'équation donnée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__014`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Additionne sans éliminer les électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Simplification jusqu'à l'équation donnée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__015`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Simplification jusqu'à l'équation donnée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__016`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__017`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Additionne sans éliminer les électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__002`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO limitant, stœchiométrie 1:1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__003`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO limitant, stœchiométrie 1:1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Cl2) = 0,40 mol.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__004`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Divise par 2 (0,20 mol).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Cl2) = 0,40 mol.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__005`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__006`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Divise par 2 (0,20 mol).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__007`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Divise par 2 (0,20 mol).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Cl2) = 0,40 mol.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__008`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Cl2) = 0,40 mol.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__009`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO limitant, stœchiométrie 1:1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__010`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Cl2) = 0,40 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__011`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO limitant, stœchiométrie 1:1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__012`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO limitant, stœchiométrie 1:1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__013`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__014`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO limitant, stœchiométrie 1:1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Cl2) = 0,40 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__015`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__016`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO limitant, stœchiométrie 1:1.
    → à la place, l'élève commet cette erreur : Divise par 2 (0,20 mol).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Cl2) = 0,40 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q6__017`
Question Q6 (0,5 pt) : Montrer que la quantité de dichlore théoriquement produite vaut 0,40 mol.
Corrigé (pour toi seulement) : Réaction totale, HClO limitant, stœchiométrie 1:1 : n(Cl2) = n(HClO) = 0,40 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO limitant, stœchiométrie 1:1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Cl2) = 0,40 mol.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__002`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__003`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
    → à la place, l'élève commet cette erreur : V = n/Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__004`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
    → à la place, l'élève commet cette erreur : V = n/Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__005`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
    → à la place, l'élève commet cette erreur : V = n/Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__006`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9,6 L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__007`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
    → à la place, l'élève commet cette erreur : V = n/Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__008`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = n·Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__009`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = n·Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__010`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = n·Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__011`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = n·Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__012`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__013`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = n·Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__014`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__015`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = n·Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__016`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = n·Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q7__017`
Question Q7 (0,5 pt) : Calculer le volume de dichlore théoriquement produit (Vm = 24 L/mol).
Corrigé (pour toi seulement) : V = n·Vm = 0,40×24 = 9,6 L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = n·Vm.
    → à la place, l'élève commet cette erreur : V = n/Vm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 9,6 L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__002`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de HCl dans 1 L = w·ρ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = w·ρ/M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,1 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__003`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de HCl dans 1 L = w·ρ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = w·ρ/M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__004`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de HCl dans 1 L = w·ρ.
    → à la place, l'élève commet cette erreur : Utilise w = 23 au lieu de 0,23.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = w·ρ/M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,1 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__005`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de HCl dans 1 L = w·ρ.
    → à la place, l'élève commet cette erreur : Utilise w = 23 au lieu de 0,23.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = w·ρ/M.
    → à la place, l'élève commet cette erreur : Oublie ρ.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,1 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__006`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de HCl dans 1 L = w·ρ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = w·ρ/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__007`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de HCl dans 1 L = w·ρ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = w·ρ/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__008`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de HCl dans 1 L = w·ρ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = w·ρ/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__009`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de HCl dans 1 L = w·ρ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = w·ρ/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__010`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de HCl dans 1 L = w·ρ.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = w·ρ/M.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__011`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de HCl dans 1 L = w·ρ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = w·ρ/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__012`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de HCl dans 1 L = w·ρ.
    → à la place, l'élève commet cette erreur : Utilise w = 23 au lieu de 0,23.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = w·ρ/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q8__013`
Question Q8 (0,75 pt) : Montrer que, d'après l'étiquette, la concentration en H3O+ de l'acide commercial vaut environ 7 mol/L.
Corrigé (pour toi seulement) : CA = w·ρ/M = 0,23×1 120,0/36,5 ≈ 7,1 mol/L (HCl acide fort : [H3O+] = c apportée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de HCl dans 1 L = w·ρ.
    → à la place, l'élève commet cette erreur : Utilise w = 23 au lieu de 0,23.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = w·ρ/M.
    → à la place, l'élève commet cette erreur : Oublie ρ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,1 mol/L.
