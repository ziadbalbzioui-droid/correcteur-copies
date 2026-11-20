# Lot 169 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_169.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Une batterie comestible
Contexte et données : Pile comestible : électrode CA/R recouverte de 0,75 mg de riboflavine R (C17H20N4O6, M = 376,36 g/mol ; couple C17H18N4O6/C17H20N4O6) et électrode CA/Q recouverte de 0,60 mg de quercétine Q (C15H10O7, M = 302,24 g/mol ; couple C15H10O7/C15H12O7). Séparateur : film d'algue Nori imbibé d'une solution d'hydrogénosulfate de sodium. Fonctionnement : 0,65 V, 48 µA pendant Δt = 12 min. NA = 6,02×10^23 mol^−1 ; e = 1,6×10^−19 C ; F = 96 500 C/mol. À l'électrode de quercétine : C15H10O7 + 2H+ + 2e− = C15H12O7. Figure 2 : courbe a croissante, courbe b décroissante (tension en fonction du temps). Figure 3 : capacité de la pile comestible ≈ 10 µAh. Figure 4 : pile NiMH de 1,2 V et 0,048 Wh.

### Fiche `une-batterie-comestible__Q1__004`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__005`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Riboflavine identifiée comme réducteur du couple.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__006`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Riboflavine identifiée comme réducteur du couple.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__007`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__008`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Riboflavine identifiée comme réducteur du couple.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__009`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée (2H+ et 2e− du côté des produits).
    → à la place, l'élève commet cette erreur : Oublie les H+.

### Fiche `une-batterie-comestible__Q1__010`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée (2H+ et 2e− du côté des produits).
    → à la place, l'élève commet cette erreur : Écrit la demi-équation dans le sens de la réduction.

### Fiche `une-batterie-comestible__Q1__011`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__012`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Riboflavine identifiée comme réducteur du couple.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__013`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée (2H+ et 2e− du côté des produits).
    → à la place, l'élève commet cette erreur : Oublie les H+.

### Fiche `une-batterie-comestible__Q1__014`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Riboflavine identifiée comme réducteur du couple.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée (2H+ et 2e− du côté des produits).
    → à la place, l'élève commet cette erreur : Écrit la demi-équation dans le sens de la réduction.

### Fiche `une-batterie-comestible__Q1__015`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__016`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée (2H+ et 2e− du côté des produits).
    → à la place, l'élève commet cette erreur : Écrit la demi-équation dans le sens de la réduction.

### Fiche `une-batterie-comestible__Q1__017`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Riboflavine identifiée comme réducteur du couple.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée (2H+ et 2e− du côté des produits).
    → à la place, l'élève commet cette erreur : Écrit la demi-équation dans le sens de la réduction.

### Fiche `une-batterie-comestible__Q2__002`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `une-batterie-comestible__Q2__003`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Répond réduction.

### Fiche `une-batterie-comestible__Q2__004`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `une-batterie-comestible__Q2__005`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation = perte d'électrons.
    → à la place, l'élève commet cette erreur : Définit l'oxydation comme un gain d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `une-batterie-comestible__Q2__006`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation = perte d'électrons.
    → à la place, l'élève commet cette erreur : Définit l'oxydation comme un gain d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La riboflavine subit une oxydation.

### Fiche `une-batterie-comestible__Q2__007`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `une-batterie-comestible__Q2__008`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation = perte d'électrons.
    → à la place, l'élève commet cette erreur : Définit l'oxydation comme un gain d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La riboflavine subit une oxydation.

### Fiche `une-batterie-comestible__Q2__009`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation = perte d'électrons.
    → à la place, l'élève commet cette erreur : Définit l'oxydation comme un gain d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Répond réduction.

### Fiche `une-batterie-comestible__Q2__010`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Répond réduction.

### Fiche `une-batterie-comestible__Q2__011`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La riboflavine subit une oxydation.

### Fiche `une-batterie-comestible__Q2__012`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La riboflavine subit une oxydation.

### Fiche `une-batterie-comestible__Q2__013`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La riboflavine subit une oxydation.

### Fiche `une-batterie-comestible__Q2__014`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Répond réduction.

### Fiche `une-batterie-comestible__Q2__015`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation = perte d'électrons.
    → à la place, l'élève commet cette erreur : Définit l'oxydation comme un gain d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `une-batterie-comestible__Q2__016`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Répond réduction.

### Fiche `une-batterie-comestible__Q2__017`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Répond réduction.

### Fiche `une-batterie-comestible__Q4__002`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Assure la circulation des ions (ferme le circuit).
    → à la place, l'élève commet cette erreur : Dit que des électrons circulent dans le film.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q4__003`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électroneutralité / séparation des réactifs.
    → à la place, l'élève commet cette erreur : Dit que le film sert seulement à rendre la pile comestible.

### Fiche `une-batterie-comestible__Q4__004`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q4__005`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Assure la circulation des ions (ferme le circuit).
    → à la place, l'élève commet cette erreur : Dit que des électrons circulent dans le film.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électroneutralité / séparation des réactifs.
    → à la place, l'élève commet cette erreur : Dit que le film sert seulement à rendre la pile comestible.

### Fiche `une-batterie-comestible__Q4__006`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électroneutralité / séparation des réactifs.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `une-batterie-comestible__Q4__007`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q4__008`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q4__009`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électroneutralité / séparation des réactifs.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `une-batterie-comestible__Q4__010`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q4__011`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Assure la circulation des ions (ferme le circuit).
    → à la place, l'élève commet cette erreur : Dit que des électrons circulent dans le film.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q4__012`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électroneutralité / séparation des réactifs.
    → à la place, l'élève commet cette erreur : Dit que le film sert seulement à rendre la pile comestible.

### Fiche `une-batterie-comestible__Q4__013`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q4__014`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q4__015`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électroneutralité / séparation des réactifs.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `une-batterie-comestible__Q4__016`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électroneutralité / séparation des réactifs.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `une-batterie-comestible__Q4__017`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Assure la circulation des ions (ferme le circuit).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q5__002`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q ≈ 3,5×10^−2 C.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `une-batterie-comestible__Q5__003`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__004`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__005`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q ≈ 3,5×10^−2 C.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
