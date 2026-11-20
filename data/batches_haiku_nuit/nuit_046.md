# Lot 046 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_046.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Étude d'une lessive multi-usages
Contexte et données : Lessive au carbonate de sodium (annoncé entre 30 et 60 % en masse). M(Na2CO3) = 106,0 g/mol ; pKA1(CO2,aq/HCO3−) = 6,4 ; pKA2(HCO3−/CO3^2−) = 10,3. Figure 1 (diagramme de distribution) : courbe 1 majoritaire à pH faible, courbe 2 au milieu, courbe 3 à pH élevé ; les courbes 2 et 3 se croisent à 50 % pour pH = 10,3. Protocole : 4,0 g de lessive dissous dans une fiole de 100,0 mL, solution diluée 10 fois, 50,0 mL titrés par HCl à cA = 1,0×10^−1 mol/L. Figure 2 : première équivalence à Véq1 = 7,5 mL (extremum de la dérivée), seconde à Véq2 = 16,9 mL. Pour du carbonate de sodium pur, Véq2 = 2·Véq1.

### Fiche `etude-d-une-lessive-multi-usages__Q7__014`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H3O+ → HCO3− + H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__015`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__016`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__017`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q8__002`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq1 = 7,5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1) et facteur 10 de dilution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(Na2CO3) ≈ 1,6 g dans 100 mL.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q8__003`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq1 = 7,5 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(Na2CO3) ≈ 1,6 g dans 100 mL.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q8__004`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq1 = 7,5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1) et facteur 10 de dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q8__005`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq1 = 7,5 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q8__006`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq1 = 7,5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1) et facteur 10 de dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 40 %, conforme à l'annonce.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 30–60 %.

### Fiche `etude-d-une-lessive-multi-usages__Q8__007`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq1 = 7,5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1) et facteur 10 de dilution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(Na2CO3) ≈ 1,6 g dans 100 mL.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q8__008`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq1 = 7,5 mL.
    → à la place, l'élève commet cette erreur : Utilise Véq2 = 16,9 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 40 %, conforme à l'annonce.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 30–60 %.

### Fiche `etude-d-une-lessive-multi-usages__Q8__009`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq1 = 7,5 mL.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(Na2CO3) ≈ 1,6 g dans 100 mL.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 40 %, conforme à l'annonce.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 30–60 %.

### Fiche `etude-d-une-lessive-multi-usages__Q8__010`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq1 = 7,5 mL.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 40 %, conforme à l'annonce.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 30–60 %.

### Fiche `etude-d-une-lessive-multi-usages__Q8__011`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq1 = 7,5 mL.
    → à la place, l'élève commet cette erreur : Utilise Véq2 = 16,9 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 40 %, conforme à l'annonce.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 30–60 %.

### Fiche `etude-d-une-lessive-multi-usages__Q8__012`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq1 = 7,5 mL.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(Na2CO3) ≈ 1,6 g dans 100 mL.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 40 %, conforme à l'annonce.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 30–60 %.

### Fiche `etude-d-une-lessive-multi-usages__Q8__013`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq1 = 7,5 mL.
    → à la place, l'élève commet cette erreur : Utilise Véq2 = 16,9 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(Na2CO3) ≈ 1,6 g dans 100 mL.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q8__014`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq1 = 7,5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1) et facteur 10 de dilution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(Na2CO3) ≈ 1,6 g dans 100 mL.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q8__015`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq1 = 7,5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1) et facteur 10 de dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 40 %, conforme à l'annonce.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 30–60 %.

### Fiche `etude-d-une-lessive-multi-usages__Q8__016`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq1 = 7,5 mL.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1) et facteur 10 de dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q8__017`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq1 = 7,5 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 40 %, conforme à l'annonce.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 30–60 %.

### Fiche `etude-d-une-lessive-multi-usages__Q9__002`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport > 2, donc présence d'autres bases.
    → à la place, l'élève commet cette erreur : Conclut à la présence d'acides.

### Fiche `etude-d-une-lessive-multi-usages__Q9__003`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport > 2, donc présence d'autres bases.

### Fiche `etude-d-une-lessive-multi-usages__Q9__004`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport > 2, donc présence d'autres bases.

### Fiche `etude-d-une-lessive-multi-usages__Q9__005`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport > 2, donc présence d'autres bases.
    → à la place, l'élève commet cette erreur : Conclut à la présence d'acides.

### Fiche `etude-d-une-lessive-multi-usages__Q9__006`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport > 2, donc présence d'autres bases.

### Fiche `etude-d-une-lessive-multi-usages__Q9__007`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport > 2, donc présence d'autres bases.

### Fiche `etude-d-une-lessive-multi-usages__Q9__008`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport > 2, donc présence d'autres bases.

### Fiche `etude-d-une-lessive-multi-usages__Q9__009`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport > 2, donc présence d'autres bases.

### Fiche `etude-d-une-lessive-multi-usages__Q9__010`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport > 2, donc présence d'autres bases.
    → à la place, l'élève commet cette erreur : Conclut à la présence d'acides.

### Fiche `etude-d-une-lessive-multi-usages__Q9__011`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport > 2, donc présence d'autres bases.

### Fiche `etude-d-une-lessive-multi-usages__Q9__012`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport > 2, donc présence d'autres bases.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `etude-d-une-lessive-multi-usages__Q9__013`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport > 2, donc présence d'autres bases.

### Fiche `etude-d-une-lessive-multi-usages__Q9__014`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport > 2, donc présence d'autres bases.

### Fiche `etude-d-une-lessive-multi-usages__Q9__015`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport > 2, donc présence d'autres bases.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `etude-d-une-lessive-multi-usages__Q9__016`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport > 2, donc présence d'autres bases.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `etude-d-une-lessive-multi-usages__Q9__017`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport > 2, donc présence d'autres bases.

---
## Exercice : HOPE, l'espoir du dihydrogène vert
Contexte et données : Production de dihydrogène vert par électrolyse de l'eau de mer, alimentée par une éolienne qui a produit 922 MWh en décembre 2023 (31 jours). Données : M(H) = 1,0 g/mol ; NA = 6,0×10^23 mol^−1 ; e = 1,6×10^−19 C ; F = 96 500 C/mol ; couples H+(aq)/H2(g) et O2(g)/H2O(ℓ) ; 1 Wh = 3 600 J ; Q = I·Δt. Électrolyse au laboratoire : U = 4,74 V ; I = 7,25 mA ; Δt = 6 min 47 s. L'industriel espère produire 400 kg de H2 par jour.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__002`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__003`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 922/31 ≈ 29,7 MWh.
    → à la place, l'élève commet cette erreur : Divise par 30 ou par 365.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__004`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__005`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__006`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__007`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__008`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 922/31 ≈ 29,7 MWh.
    → à la place, l'élève commet cette erreur : Divise par 30 ou par 365.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__009`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__010`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__011`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 922/31 ≈ 29,7 MWh.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__012`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__013`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__014`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__015`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 922/31 ≈ 29,7 MWh.
