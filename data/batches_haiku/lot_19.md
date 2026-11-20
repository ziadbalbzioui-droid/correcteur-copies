# Lot 19 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_19.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `une-batterie-comestible__Q5__000`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions µA → A et min → s.
    → à la place, l'élève commet cette erreur : Utilise 48 A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__001`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions µA → A et min → s.
    → à la place, l'élève commet cette erreur : Utilise 48 A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q6__000`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne = Q/F.
    → à la place, l'élève commet cette erreur : ne = Q/e (nombre d'électrons, pas une quantité de matière).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__001`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne = Q/F.
    → à la place, l'élève commet cette erreur : ne = Q/e (nombre d'électrons, pas une quantité de matière).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,6×10^−7 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `une-batterie-comestible__Q7__000`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) consommée = ne/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__001`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
    → à la place, l'élève commet cette erreur : Masse laissée en mg.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9 %, donc pas déchargée.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `une-batterie-comestible__Q8__000`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Pas d'explication.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q8__001`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Pas d'explication.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q9__000`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = E/U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = 4,0×10^−2 Ah.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec ≈ 10 µAh : application limitée.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `une-batterie-comestible__Q9__001`
Question Q9 (0,75 pt) : Calculer la capacité (en Ah) de la pile NiMH (1,2 V ; 0,048 Wh). Discuter la possibilité d'une réelle application de la batterie comestible.
Corrigé (pour toi seulement) : E = U·Q ⇒ Q = E/U = 0,048/1,2 = 4,0×10^−2 Ah. Pile comestible ≈ 10 µAh = 1,0×10^−5 Ah, soit environ 4 000 fois moins : remplacement peu envisageable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = E/U.
    → à la place, l'élève commet cette erreur : Q = E·U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^−2 Ah.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec ≈ 10 µAh : application limitée.
    → à la place, l'élève commet cette erreur : Compare sans convertir les µAh.

---
## Exercice : Une synthèse non totale, l'estérification
Contexte et données : Protocole : 0,150 mol d'acide éthanoïque + 0,150 mol d'éthanol, 0,5 mL d'acide sulfurique concentré, pierre ponce, réfrigérant à eau, chauffage à reflux 1 h. Trois montages proposés : montage 1 = distillation ; montage 2 = chauffage à reflux (élément 1 : chauffe-ballon ; élément 2 : réfrigérant à boules vertical) ; montage 3 = Dean-Stark. M(H) = 1,0 ; M(C) = 12,0 ; M(O) = 16,0 g/mol. Équation : CH3COOH + C2H5OH ⇄ CH3COOC2H5 + H2O. Qr = (n_ester·n_eau)/(n_acide·n_alcool). (K − 1)τ² + 2Kτ + K = 0 avec K = 4,0 ; solutions τ1 = 0,67 et τ2 = 2,0.

### Fiche `une-synthese-non-totale-l-esterification__Q1__000`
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
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réfrigérant : condense les vapeurs, évite les pertes.

### Fiche `une-synthese-non-totale-l-esterification__Q1__001`
Question Q1 (0,75 pt) : Choisir un montage adapté à la synthèse et indiquer l'intérêt des éléments 1 et 2.
Corrigé (pour toi seulement) : Montage 2 (chauffage à reflux). Élément 1, chauffe-ballon : augmente la température (facteur cinétique), la réaction est plus rapide. Élément 2, réfrigérant : condense les vapeurs qui retombent dans le ballon, pas de perte de matière.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Montage 2 : chauffage à reflux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chauffe-ballon : la température accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit que le chauffage déplace l'équilibre / augmente le rendement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réfrigérant : condense les vapeurs, évite les pertes.

### Fiche `une-synthese-non-totale-l-esterification__Q2__000`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente la vitesse (sans modifier l'état final).

### Fiche `une-synthese-non-totale-l-esterification__Q2__001`
Question Q2 (0,5 pt) : Indiquer le rôle de l'acide sulfurique et l'intérêt de son ajout.
Corrigé (pour toi seulement) : Catalyseur (n'apparaît pas dans le bilan) : il augmente la vitesse de réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente la vitesse (sans modifier l'état final).

### Fiche `une-synthese-non-totale-l-esterification__Q3__000`
Question Q3 (0,5 pt) : Calculer la masse d'ester si la réaction était totale.
Corrigé (pour toi seulement) : Mélange stœchiométrique : n_ester,max = 0,150 mol ; M(C4H8O2) = 88,0 g/mol ; m = 0,150×88,0 = 13,2 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : M(ester) = 88,0 g/mol.
    → à la place, l'élève commet cette erreur : Formule brute de l'ester fausse (M erronée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 13,2 g.
    → à la place, l'élève commet cette erreur : Utilise n = 0,300 mol.

### Fiche `une-synthese-non-totale-l-esterification__Q3__001`
Question Q3 (0,5 pt) : Calculer la masse d'ester si la réaction était totale.
Corrigé (pour toi seulement) : Mélange stœchiométrique : n_ester,max = 0,150 mol ; M(C4H8O2) = 88,0 g/mol ; m = 0,150×88,0 = 13,2 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(ester) = 88,0 g/mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 13,2 g.
    → à la place, l'élève commet cette erreur : Utilise n = 0,300 mol.

### Fiche `une-synthese-non-totale-l-esterification__Q4__000`
Question Q4 (1 pt) : Rappeler la définition du taux d'avancement ; montrer que K = τ²/(1 − τ)².
Corrigé (pour toi seulement) : τ = xf/xmax. Tableau d'avancement : à l'équilibre n_ester = n_eau = xf et n_acide = n_alcool = n0 − xf ; xmax = n0 ⇒ xf = τ·n0. K = xf²/(n0 − xf)² = τ²n0²/(n0²(1 − τ)²) = τ²/(1 − τ)².
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = xf/xmax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités à l'équilibre (tableau d'avancement).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = n0 et xf = τ·n0.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à τ²/(1 − τ)².
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `une-synthese-non-totale-l-esterification__Q4__001`
Question Q4 (1 pt) : Rappeler la définition du taux d'avancement ; montrer que K = τ²/(1 − τ)².
Corrigé (pour toi seulement) : τ = xf/xmax. Tableau d'avancement : à l'équilibre n_ester = n_eau = xf et n_acide = n_alcool = n0 − xf ; xmax = n0 ⇒ xf = τ·n0. K = xf²/(n0 − xf)² = τ²n0²/(n0²(1 − τ)²) = τ²/(1 − τ)².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = xf/xmax.
    → à la place, l'élève commet cette erreur : τ = xmax/xf.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quantités à l'équilibre (tableau d'avancement).
    → à la place, l'élève commet cette erreur : Quantités à l'équilibre fausses (n0 + xf).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xmax = n0 et xf = τ·n0.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à τ²/(1 − τ)².
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `une-synthese-non-totale-l-esterification__Q5__000`
Question Q5 (0,25 pt) : Choisir, en justifiant, le taux d'avancement final réel parmi τ1 = 0,67 et τ2 = 2,0.
Corrigé (pour toi seulement) : xf ≤ xmax donc τ ≤ 1 : τ = 0,67.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≤ 1, donc τ1 = 0,67.

### Fiche `une-synthese-non-totale-l-esterification__Q5__001`
Question Q5 (0,25 pt) : Choisir, en justifiant, le taux d'avancement final réel parmi τ1 = 0,67 et τ2 = 2,0.
Corrigé (pour toi seulement) : xf ≤ xmax donc τ ≤ 1 : τ = 0,67.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≤ 1, donc τ1 = 0,67.
    → à la place, l'élève commet cette erreur : Choisit 2,0 (« plus grand rendement »).

### Fiche `une-synthese-non-totale-l-esterification__Q6__000`
Question Q6 (0,5 pt) : Déterminer la masse d'ester produite.
Corrigé (pour toi seulement) : n_ester = τ·n0 = 0,67×0,150 ≈ 0,10 mol ; m = 0,10×88,0 ≈ 8,8 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = τ·n0·M (ou τ × 13,2 g).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 8,8 g.

### Fiche `une-synthese-non-totale-l-esterification__Q6__001`
Question Q6 (0,5 pt) : Déterminer la masse d'ester produite.
Corrigé (pour toi seulement) : n_ester = τ·n0 = 0,67×0,150 ≈ 0,10 mol ; m = 0,10×88,0 ≈ 8,8 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = τ·n0·M (ou τ × 13,2 g).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 8,8 g.

### Fiche `une-synthese-non-totale-l-esterification__Q7__000`
Question Q7 (0,5 pt) : Proposer deux modifications pour améliorer le rendement.
Corrigé (pour toi seulement) : Éliminer l'eau au fur et à mesure (montage Dean-Stark) ; mettre un réactif en excès.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (eau ou ester).
    → à la place, l'élève commet cette erreur : Propose d'ajouter plus de catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Excès d'un réactif.
    → à la place, l'élève commet cette erreur : Propose de chauffer plus longtemps.

### Fiche `une-synthese-non-totale-l-esterification__Q7__001`
Question Q7 (0,5 pt) : Proposer deux modifications pour améliorer le rendement.
Corrigé (pour toi seulement) : Éliminer l'eau au fur et à mesure (montage Dean-Stark) ; mettre un réactif en excès.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (eau ou ester).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Excès d'un réactif.

---
## Exercice : Utilisation médicale du technétium
Contexte et données : Le technétium 99 (Tc, Z = 43) est obtenu par désintégration β− du molybdène 99 (Mo, Z = 42). Diagramme (N,Z) : isotopes stables du molybdène Mo95, Mo96, Mo97, Mo98 (et d'autres). Demi-vies : Mo99 66 h (β−) ; Tc99* 6 h (émission γ). h = 6,63×10^−34 J·s ; 1 eV = 1,60×10^−19 J ; E = h·ν ; rayons γ pour ν > 3×10^19 Hz. ETc = 141 keV ; A0 ≈ 700 MBq ; dN/dt + λN = 0 ; A = λ·N. Précautions tant que l'activité dépasse 3 % de A0. Thallium 201 : demi-vie 3,04 jours, γ de 167 keV, 0,8267 €/MBq, 1 injection ; technétium 99 : 6 h, 141 keV, 0,0378 €/MBq, 2 injections.

### Fiche `utilisation-medicale-du-technetium__Q10__000`
Question Q10 (0,75 pt) : Déterminer la durée pendant laquelle le patient doit respecter les précautions (activité > 3 % de A0).
Corrigé (pour toi seulement) : A0·e^(−λt) = 0,03·A0 ⇒ t = −ln(0,03)/λ = −ln(0,03)×6 h/ln2 ≈ 30 h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition A = 0,03·A0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = −ln(0,03)·t1/2/ln2.
    → à la place, l'élève commet cette erreur : Oublie le signe moins (durée négative).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 30 h.

### Fiche `utilisation-medicale-du-technetium__Q10__001`
Question Q10 (0,75 pt) : Déterminer la durée pendant laquelle le patient doit respecter les précautions (activité > 3 % de A0).
Corrigé (pour toi seulement) : A0·e^(−λt) = 0,03·A0 ⇒ t = −ln(0,03)/λ = −ln(0,03)×6 h/ln2 ≈ 30 h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition A = 0,03·A0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,03)·t1/2/ln2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 30 h.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `utilisation-medicale-du-technetium__Q11__000`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage justifié (une seule injection).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Inconvénient non justifié.

### Fiche `utilisation-medicale-du-technetium__Q11__001`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification de l'inconvénient avec les données.

### Fiche `utilisation-medicale-du-technetium__Q1__000`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q2__000`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.

### Fiche `utilisation-medicale-du-technetium__Q2__001`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.

### Fiche `utilisation-medicale-du-technetium__Q3__000`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée.
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q4__000`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q4__001`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q5__000`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__001`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q6__000`
Question Q6 (0,25 pt) : Justifier l'utilisation d'un protège-seringue au verre plombé.
Corrigé (pour toi seulement) : Protéger le personnel des rayons γ, ionisants et dangereux (lésions, mutations, cancers).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Protection contre les rayonnements ionisants γ.

### Fiche `utilisation-medicale-du-technetium__Q7__001`
Question Q7 (0,75 pt) : Résoudre l'équation différentielle pour exprimer N(t) en fonction de N0 et λ.
Corrigé (pour toi seulement) : dN/dt = −λN : solutions N = K·e^(−λt) ; à t = 0, N = N0 ⇒ K = N0 : N(t) = N0·e^(−λt).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forme générale K·e^(−λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale N(0) = N0.
    → à la place, l'élève commet cette erreur : Ne détermine pas la constante.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t) = N0·e^(−λt).

### Fiche `utilisation-medicale-du-technetium__Q8__000`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·N0·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q8__001`
Question Q8 (0,5 pt) : Montrer que A(t) = A0·e^(−λt).
Corrigé (pour toi seulement) : A = λN = λ·N0·e^(−λt) = A0·e^(−λt) avec A0 = λ·N0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·N0·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification A0 = λ·N0.

### Fiche `utilisation-medicale-du-technetium__Q9__001`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln et signe correct.
    → à la place, l'élève commet cette erreur : Erreur de signe sur ln(1/2).

---
## Exercice : Viscosimètre à chute de bille
Contexte et données : Bille d'acier en chute verticale dans l'huile C ; axe Oz vertical vers le bas, vecteur unitaire k. Données : ρh = 8,31×10^2 kg/m³ ; ρb = 1,06×10^3 kg/m³ ; r = 0,993 mm ; g = 9,81 m/s² ; Vb = (4/3)π·r³ ; compatibilité : |x − xref|/u(x). Forces : poids P ; poussée d'Archimède PA = −ρh·Vb·g·k ; frottement f = −α·ηC·v·k, avec α = 1,92×10^−2 m. vlim = 5,37 mm/s ; ηréf = 0,093 N·m^−2·s ; u(ηC) = 0,003 N·m^−2·s. Solution : v(t) = vlim·(1 − e^(−t/τ)), τ = 4ρb·π·r³/(3α·ηC). Hauteur du tube ≈ 15 cm.

### Fiche `viscosimetre-a-chute-de-bille__Q1__000`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q2__000`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmente, car proportionnelle à v.

### Fiche `viscosimetre-a-chute-de-bille__Q2__001`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `viscosimetre-a-chute-de-bille__Q4__000`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : P = PA + f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q5__001`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (mm → m) et unité.

### Fiche `viscosimetre-a-chute-de-bille__Q7__001`
Question Q7 (0,75 pt) : Avec la deuxième loi de Newton, montrer que a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Corrigé (pour toi seulement) : Système {bille}, référentiel galiléen : P + PA + f = m·a. Projection sur Oz : m·g − ρh·Vb·g − α·ηC·v = m·a ⇒ a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection avec les bons signes.
    → à la place, l'élève commet cette erreur : Frottement compté positivement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.

### Fiche `viscosimetre-a-chute-de-bille__Q8__001`
Question Q8 (0,5 pt) : En déduire l'équation différentielle dv/dt + (3α·ηC/(4ρb·π·r³))·v = g·(1 − ρh/ρb).
Corrigé (pour toi seulement) : a = dv/dt et m = ρb·Vb = ρb·(4/3)π·r³ : dv/dt = g(1 − ρh/ρb) − 3α·ηC·v/(4ρb·π·r³).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = dv/dt et m = ρb·Vb.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Remplacement de Vb et forme finale.
    → à la place, l'élève commet cette erreur : Erreur dans le remplacement de Vb (facteur 3/4 inversé).

### Fiche `viscosimetre-a-chute-de-bille__Q9__000`
Question Q9 (0,75 pt) : Calculer τ avec ηréf ; justifier que la vitesse est pratiquement égale à vlim durant tout le mouvement (tube de 15 cm).
Corrigé (pour toi seulement) : τ = 4×1,06×10^3×π×(0,993×10^−3)³/(3×1,92×10^−2×0,093) ≈ 2,4×10^−3 s. Régime permanent atteint après environ 5τ ≈ 0,012 s, négligeable devant la durée de chute (0,15/5,37×10^−3 ≈ 28 s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,4×10^−3 s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent atteint après environ 5τ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec la durée de parcours (≈ 28 s) ou la distance : hypothèse justifiée.

### Fiche `viscosimetre-a-chute-de-bille__Q9__001`
Question Q9 (0,75 pt) : Calculer τ avec ηréf ; justifier que la vitesse est pratiquement égale à vlim durant tout le mouvement (tube de 15 cm).
Corrigé (pour toi seulement) : τ = 4×1,06×10^3×π×(0,993×10^−3)³/(3×1,92×10^−2×0,093) ≈ 2,4×10^−3 s. Régime permanent atteint après environ 5τ ≈ 0,012 s, négligeable devant la durée de chute (0,15/5,37×10^−3 ≈ 28 s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 2,4×10^−3 s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 sur r³.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent atteint après environ 5τ.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec la durée de parcours (≈ 28 s) ou la distance : hypothèse justifiée.
