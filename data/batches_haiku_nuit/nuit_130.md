# Lot 130 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_130.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__006`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq = 14,0 mL.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA ≈ 7,0 mol/L : conforme à Q8.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__007`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq = 14,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__008`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 500.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__009`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq = 14,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__010`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 500.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__011`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 500.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__012`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq = 14,0 mL.
    → à la place, l'élève commet cette erreur : Lit Véq au pH = 7 de façon imprécise.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 500.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA ≈ 7,0 mol/L : conforme à Q8.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__013`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 500.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__014`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq = 14,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__015`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__016`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__017`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__002`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Lit l'abscisse où C = 0,20 sur une autre courbe.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 100 jours.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__003`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (x = xf/2).
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Lit l'abscisse où C = 0,20 sur une autre courbe.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 100 jours.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__004`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Lit l'abscisse où C = 0,20 sur une autre courbe.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__005`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction totale : C = C0/2 = 0,20 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__006`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Lit l'abscisse où C = 0,20 sur une autre courbe.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 100 jours.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__007`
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

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__008`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction totale : C = C0/2 = 0,20 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__009`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction totale : C = C0/2 = 0,20 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 100 jours.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__010`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Lit l'abscisse où C = 0,20 sur une autre courbe.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__011`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (x = xf/2).
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 100 jours.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__012`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction totale : C = C0/2 = 0,20 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__013`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction totale : C = C0/2 = 0,20 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__014`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réaction totale : C = C0/2 = 0,20 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__015`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (x = xf/2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__016`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (x = xf/2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Lit l'abscisse où C = 0,20 sur une autre courbe.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 100 jours.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q13__017`
Question Q13 (0,75 pt) : Définir le temps de demi-réaction et expliquer comment le mesurer sur la courbe « 30 °C ».
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. La réaction est totale : on lit l'abscisse du point où C = C0/2 = 0,20 mol/L, soit t1/2 ≈ 100 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (x = xf/2).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réaction totale : C = C0/2 = 0,20 mol/L.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 100 jours.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__002`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus la température est élevée, plus la réaction est rapide.
    → à la place, l'élève commet cette erreur : Conclusion inversée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__003`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus la température est élevée, plus la réaction est rapide.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__004`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des t1/2 des trois courbes.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus la température est élevée, plus la réaction est rapide.
    → à la place, l'élève commet cette erreur : Conclusion inversée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__005`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__006`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des t1/2 des trois courbes.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus la température est élevée, plus la réaction est rapide.
    → à la place, l'élève commet cette erreur : Conclusion inversée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__007`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des t1/2 des trois courbes.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus la température est élevée, plus la réaction est rapide.
    → à la place, l'élève commet cette erreur : Conclusion inversée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__008`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__009`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des t1/2 des trois courbes.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__010`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__011`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des t1/2 des trois courbes.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus la température est élevée, plus la réaction est rapide.
    → à la place, l'élève commet cette erreur : Conclusion inversée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__012`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__013`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__014`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__015`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__016`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des t1/2 des trois courbes.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus la température est élevée, plus la réaction est rapide.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q14__017`
Question Q14 (0,5 pt) : Caractériser, à l'aide des temps de demi-réaction, l'influence de la température sur la cinétique.
Corrigé (pour toi seulement) : t1/2 est plus court à 35 °C qu'à 30 °C, lui-même plus court qu'à 20 °C : la température est un facteur cinétique, elle accélère la dégradation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des t1/2 des trois courbes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus la température est élevée, plus la réaction est rapide.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__002`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__003`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Basse température : dégradation ralentie.
    → à la place, l'élève commet cette erreur : Invoque l'évaporation du produit.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__004`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Basse température : dégradation ralentie.
    → à la place, l'élève commet cette erreur : Invoque l'évaporation du produit.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__005`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Basse température : dégradation ralentie.
    → à la place, l'élève commet cette erreur : Invoque l'évaporation du produit.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__006`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Basse température : dégradation ralentie.
    → à la place, l'élève commet cette erreur : Invoque l'évaporation du produit.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__007`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.
