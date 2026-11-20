# Lot 171 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_171.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `une-batterie-comestible__Q8__008`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La tension augmente pendant la charge.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q8__009`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La tension augmente pendant la charge.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q8__010`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe a.
    → à la place, l'élève commet cette erreur : Choisit la courbe b.

### Fiche `une-batterie-comestible__Q8__011`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q8__012`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe a.
    → à la place, l'élève commet cette erreur : Choisit la courbe b.

### Fiche `une-batterie-comestible__Q8__013`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La tension augmente pendant la charge.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q8__014`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Pas d'explication.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe a.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `une-batterie-comestible__Q8__015`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Pas d'explication.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe a.
    → à la place, l'élève commet cette erreur : Choisit la courbe b.

### Fiche `une-batterie-comestible__Q8__016`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Pas d'explication.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q8__017`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La tension augmente pendant la charge.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q9__002`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = E/U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^−2 Ah.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

### Fiche `une-batterie-comestible__Q9__003`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = E/U.
    → à la place, l'élève commet cette erreur : Q = E·U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^−2 Ah.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

### Fiche `une-batterie-comestible__Q9__004`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = E/U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^−2 Ah.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec ≈ 10 µAh : application limitée.
    → à la place, l'élève commet cette erreur : Compare sans convertir les µAh.

### Fiche `une-batterie-comestible__Q9__005`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = E/U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

### Fiche `une-batterie-comestible__Q9__006`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = E/U.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec ≈ 10 µAh : application limitée.
    → à la place, l'élève commet cette erreur : Compare sans convertir les µAh.

### Fiche `une-batterie-comestible__Q9__007`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = E/U.
    → à la place, l'élève commet cette erreur : Q = E·U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

### Fiche `une-batterie-comestible__Q9__008`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = E/U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec ≈ 10 µAh : application limitée.
    → à la place, l'élève commet cette erreur : Compare sans convertir les µAh.

### Fiche `une-batterie-comestible__Q9__009`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = E/U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec ≈ 10 µAh : application limitée.
    → à la place, l'élève commet cette erreur : Compare sans convertir les µAh.

### Fiche `une-batterie-comestible__Q9__010`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = E/U.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec ≈ 10 µAh : application limitée.
    → à la place, l'élève commet cette erreur : Compare sans convertir les µAh.

### Fiche `une-batterie-comestible__Q9__011`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = E/U.
    → à la place, l'élève commet cette erreur : Q = E·U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

### Fiche `une-batterie-comestible__Q9__012`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = E/U.
    → à la place, l'élève commet cette erreur : Q = E·U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

### Fiche `une-batterie-comestible__Q9__013`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = E/U.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^−2 Ah.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

### Fiche `une-batterie-comestible__Q9__014`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = E/U.
    → à la place, l'élève commet cette erreur : Q = E·U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

### Fiche `une-batterie-comestible__Q9__015`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = E/U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

### Fiche `une-batterie-comestible__Q9__016`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = E/U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^−2 Ah.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec ≈ 10 µAh : application limitée.
    → à la place, l'élève commet cette erreur : Compare sans convertir les µAh.

### Fiche `une-batterie-comestible__Q9__017`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = E/U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec ≈ 10 µAh : application limitée.

---
## Exercice : Une synthèse non totale, l'estérification
Contexte et données : Protocole : 0,150 mol d'acide éthanoïque + 0,150 mol d'éthanol, 0,5 mL d'acide sulfurique concentré, pierre ponce, réfrigérant à eau, chauffage à reflux 1 h. Trois montages proposés : montage 1 = distillation ; montage 2 = chauffage à reflux (élément 1 : chauffe-ballon ; élément 2 : réfrigérant à boules vertical) ; montage 3 = Dean-Stark. M(H) = 1,0 ; M(C) = 12,0 ; M(O) = 16,0 g/mol. Équation : CH3COOH + C2H5OH ⇄ CH3COOC2H5 + H2O. Qr = (n_ester·n_eau)/(n_acide·n_alcool). (K − 1)τ² + 2Kτ + K = 0 avec K = 4,0 ; solutions τ1 = 0,67 et τ2 = 2,0.

### Fiche `une-synthese-non-totale-l-esterification__Q1__002`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Montage 2 : chauffage à reflux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chauffe-ballon : la température accélère la réaction.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réfrigérant : condense les vapeurs, évite les pertes.

### Fiche `une-synthese-non-totale-l-esterification__Q1__003`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Montage 2 : chauffage à reflux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réfrigérant : condense les vapeurs, évite les pertes.

### Fiche `une-synthese-non-totale-l-esterification__Q1__004`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Montage 2 : chauffage à reflux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chauffe-ballon : la température accélère la réaction.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réfrigérant : condense les vapeurs, évite les pertes.

### Fiche `une-synthese-non-totale-l-esterification__Q1__005`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Montage 2 : chauffage à reflux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chauffe-ballon : la température accélère la réaction.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réfrigérant : condense les vapeurs, évite les pertes.

### Fiche `une-synthese-non-totale-l-esterification__Q1__006`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Montage 2 : chauffage à reflux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chauffe-ballon : la température accélère la réaction.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réfrigérant : condense les vapeurs, évite les pertes.

### Fiche `une-synthese-non-totale-l-esterification__Q1__007`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Montage 2 : chauffage à reflux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réfrigérant : condense les vapeurs, évite les pertes.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `une-synthese-non-totale-l-esterification__Q1__008`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Montage 2 : chauffage à reflux.
    → à la place, l'élève commet cette erreur : Choisit la distillation (montage 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit que le chauffage déplace l'équilibre / augmente le rendement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réfrigérant : condense les vapeurs, évite les pertes.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `une-synthese-non-totale-l-esterification__Q1__009`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Montage 2 : chauffage à reflux.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit que le chauffage déplace l'équilibre / augmente le rendement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réfrigérant : condense les vapeurs, évite les pertes.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `une-synthese-non-totale-l-esterification__Q1__010`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Montage 2 : chauffage à reflux.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chauffe-ballon : la température accélère la réaction.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réfrigérant : condense les vapeurs, évite les pertes.

### Fiche `une-synthese-non-totale-l-esterification__Q1__011`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Montage 2 : chauffage à reflux.
    → à la place, l'élève commet cette erreur : Choisit la distillation (montage 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit que le chauffage déplace l'équilibre / augmente le rendement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réfrigérant : condense les vapeurs, évite les pertes.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `une-synthese-non-totale-l-esterification__Q1__012`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Montage 2 : chauffage à reflux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chauffe-ballon : la température accélère la réaction.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réfrigérant : condense les vapeurs, évite les pertes.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `une-synthese-non-totale-l-esterification__Q1__013`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Montage 2 : chauffage à reflux.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chauffe-ballon : la température accélère la réaction.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réfrigérant : condense les vapeurs, évite les pertes.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `une-synthese-non-totale-l-esterification__Q1__014`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Montage 2 : chauffage à reflux.
    → à la place, l'élève commet cette erreur : Choisit la distillation (montage 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réfrigérant : condense les vapeurs, évite les pertes.

### Fiche `une-synthese-non-totale-l-esterification__Q1__015`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Montage 2 : chauffage à reflux.
    → à la place, l'élève commet cette erreur : Choisit la distillation (montage 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit que le chauffage déplace l'équilibre / augmente le rendement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réfrigérant : condense les vapeurs, évite les pertes.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `une-synthese-non-totale-l-esterification__Q1__016`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Montage 2 : chauffage à reflux.
    → à la place, l'élève commet cette erreur : Choisit la distillation (montage 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit que le chauffage déplace l'équilibre / augmente le rendement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réfrigérant : condense les vapeurs, évite les pertes.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `une-synthese-non-totale-l-esterification__Q1__017`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Montage 2 : chauffage à reflux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit que le chauffage déplace l'équilibre / augmente le rendement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réfrigérant : condense les vapeurs, évite les pertes.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `une-synthese-non-totale-l-esterification__Q2__002`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente la vitesse (sans modifier l'état final).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `une-synthese-non-totale-l-esterification__Q2__003`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente la vitesse (sans modifier l'état final).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `une-synthese-non-totale-l-esterification__Q2__004`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmente la vitesse (sans modifier l'état final).

### Fiche `une-synthese-non-totale-l-esterification__Q2__005`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente la vitesse (sans modifier l'état final).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `une-synthese-non-totale-l-esterification__Q2__006`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmente la vitesse (sans modifier l'état final).

### Fiche `une-synthese-non-totale-l-esterification__Q2__007`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente la vitesse (sans modifier l'état final).

### Fiche `une-synthese-non-totale-l-esterification__Q2__008`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente la vitesse (sans modifier l'état final).

### Fiche `une-synthese-non-totale-l-esterification__Q2__009`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente la vitesse (sans modifier l'état final).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.
