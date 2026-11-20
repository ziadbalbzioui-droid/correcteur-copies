# Lot 05 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_05.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `etude-d-une-lessive-multi-usages__Q2__001`
Question Q2 (0,5 pt) : Identifier, en justifiant, les espèces associées aux courbes 1, 2 et 3.
Corrigé (pour toi seulement) : Courbe 1 : CO2(aq) (prédomine à pH < 6,4) ; courbe 2 : HCO3− ; courbe 3 : CO3^2− (prédomine à pH > 10,3).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbes 1 et 3 attribuées avec justification par le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe 2 = HCO3−.

### Fiche `etude-d-une-lessive-multi-usages__Q3__000`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 1 et 2.

### Fiche `etude-d-une-lessive-multi-usages__Q3__001`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 1 et 2.

### Fiche `etude-d-une-lessive-multi-usages__Q4__000`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton / formation de HO−.

### Fiche `etude-d-une-lessive-multi-usages__Q6__000`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `etude-d-une-lessive-multi-usages__Q7__000`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__001`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q8__000`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq1 = 7,5 mL.
    → à la place, l'élève commet cette erreur : Utilise Véq2 = 16,9 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q8__001`
Question Q8 (1 pt) : Déterminer le pourcentage massique de Na2CO3 dans la lessive. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq1 = 7,5 mL ; cc = cA·Véq1/Vc = 0,10×7,5/50,0 = 1,5×10^−2 mol/L ; c = 10·cc ; m = c·V·M = 0,15×0,1000×106,0 ≈ 1,59 g ; w = 1,59/4,0 ≈ 40 %, compris entre 30 et 60 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq1 = 7,5 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1) et facteur 10 de dilution.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(Na2CO3) ≈ 1,6 g dans 100 mL.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 40 %, conforme à l'annonce.

### Fiche `etude-d-une-lessive-multi-usages__Q9__000`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport > 2, donc présence d'autres bases.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `etude-d-une-lessive-multi-usages__Q9__001`
Question Q9 (0,25 pt) : Comparer Véq1 et Véq2 pour la lessive ; en déduire la nature probable d'autres espèces présentes.
Corrigé (pour toi seulement) : Véq2/Véq1 = 16,9/7,5 ≈ 2,3 > 2 : il a fallu plus d'acide, la lessive contient d'autres espèces basiques (par exemple des hydrogénocarbonates).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport > 2, donc présence d'autres bases.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

---
## Exercice : HOPE, l'espoir du dihydrogène vert
Contexte et données : Production de dihydrogène vert par électrolyse de l'eau de mer, alimentée par une éolienne qui a produit 922 MWh en décembre 2023 (31 jours). Données : M(H) = 1,0 g/mol ; NA = 6,0×10^23 mol^−1 ; e = 1,6×10^−19 C ; F = 96 500 C/mol ; couples H+(aq)/H2(g) et O2(g)/H2O(ℓ) ; 1 Wh = 3 600 J ; Q = I·Δt. Électrolyse au laboratoire : U = 4,74 V ; I = 7,25 mA ; Δt = 6 min 47 s. L'industriel espère produire 400 kg de H2 par jour.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q1__001`
Question Q1 (0,25 pt) : Déterminer, en MWh, l'énergie moyenne produite chaque jour par l'éolienne en décembre 2023.
Corrigé (pour toi seulement) : 922/31 ≈ 29,7 MWh par jour.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 922/31 ≈ 29,7 MWh.
    → à la place, l'élève commet cette erreur : Divise par 30 ou par 365.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__000`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q3__001`
Question Q3 (0,75 pt) : Écrire les demi-équations des deux couples et associer chaque demi-équation à une électrode.
Corrigé (pour toi seulement) : Réduction (électrode reliée à la borne −) : 2H+ + 2e− = H2. Oxydation (électrode reliée à la borne +) : 2H2O = O2 + 4H+ + 4e−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O = O2 + 4H+ + 4e−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction à l'électrode reliée à la borne −, oxydation à la borne +.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__000`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison des demi-équations avec le même nombre d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H2O → 2H2 + O2.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q4__001`
Question Q4 (0,5 pt) : En déduire l'équation de la réaction ayant lieu dans l'électrolyseur.
Corrigé (pour toi seulement) : 2 × (2H+ + 2e− = H2) + (2H2O = O2 + 4H+ + 4e−) ⇒ 2H2O → 2H2 + O2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison des demi-équations avec le même nombre d'électrons.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H2O → 2H2 + O2.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__000`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = I·Δt/F.
    → à la place, l'élève commet cette erreur : n = I·Δt·F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : Δt = 407 s, I en A.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,06×10^−5 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q5__001`
Question Q5 (0,75 pt) : Exprimer en fonction de I, Δt et F la quantité de matière d'électrons échangés ; calculer sa valeur.
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ⇒ n(e−) = I·Δt/F = 7,25×10^−3×407/96 500 ≈ 3,06×10^−5 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = I·Δt/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : Δt = 407 s, I en A.
    → à la place, l'élève commet cette erreur : Garde I en mA.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,06×10^−5 mol.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__000`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H2) = n(e−)/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q6__001`
Question Q6 (0,75 pt) : Montrer que la masse de dihydrogène produite vaut 3,06×10^−5 g.
Corrigé (pour toi seulement) : D'après 2H+ + 2e− = H2 : n(H2) = n(e−)/2 ≈ 1,53×10^−5 mol ; m = n·M(H2) = 1,53×10^−5×2,0 ≈ 3,06×10^−5 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H2) = n(e−)/2.
    → à la place, l'élève commet cette erreur : n(H2) = 2·n(e−).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : M(H2) = 2,0 g/mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 3,06×10^−5 g.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__000`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = U·I·Δt.
    → à la place, l'élève commet cette erreur : E = U·I (oubli de Δt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E400 ≈ 1,8×10^11 J.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q7__001`
Question Q7 (1 pt) : Calculer l'énergie nécessaire, dans ces conditions, pour produire 400 kg de dihydrogène. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie au laboratoire : E = U·I·Δt = 4,74×7,25×10^−3×407 ≈ 14,0 J pour 3,06×10^−5 g. Par proportionnalité : E400 = 14,0×400×10^3/3,06×10^−5 ≈ 1,83×10^11 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Passer par n(H2) = 2×10^5 mol, n(e−) = 4×10^5 mol, Q = n·F, E = U·Q.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = U·I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E ≈ 14,0 J au laboratoire.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité avec 400 kg = 4,00×10^5 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E400 ≈ 1,8×10^11 J.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__000`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion en MWh (≈ 51 MWh).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 29,7 MWh et commentaire.

### Fiche `hope-l-espoir-du-dihydrogene-vert__Q8__001`
Question Q8 (0,5 pt) : Vérifier si ce résultat est cohérent avec celui de Q1. Commenter.
Corrigé (pour toi seulement) : 1,83×10^11 J / 3 600 ≈ 5,08×10^7 Wh ≈ 50,8 MWh > 29,7 MWh : l'éolienne seule ne suffit pas (il en faudrait deux), sauf si l'électrolyseur industriel est plus performant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion en MWh (≈ 51 MWh).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 29,7 MWh et commentaire.

---
## Exercice : Installation d'un panneau routier
Contexte et données : Panneau lumineux alimenté par un panneau solaire (silicium, gap Egap = 1,12 eV entre bande de valence et bande de conduction) avec batterie et radar. Données : h = 6,63×10^−34 J·s ; 1 eV = 1,60×10^−19 J ; c = 3,00×10^8 m/s ; Ps = 1 000 W/m² ; vlim = 30 km/h ; vitesse seuil d'allumage 25 km/h ; fE = 24,125 GHz ; |Δf| = 2·fE·v/c. Figure 2 : le spectre solaire au sol s'étend d'environ 300 à 2 500 nm, l'essentiel de la puissance se situe entre 400 et 1 100 nm. Panneau : Umax = 23,76 V ; Imax = 0,89 A ; rendement annoncé 12 % ; dimensions 795 × 220 mm. Véhicule qui s'approche : |Δf| = 2 010 Hz. Batterie de 4 000 mAh ; Imoyenne = 0,79 A.

### Fiche `installation-d-un-panneau-routier__Q10__000`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `installation-d-un-panneau-routier__Q10__001`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `installation-d-un-panneau-routier__Q1__000`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absorption d'un photon d'énergie suffisante (≥ Egap).
    → à la place, l'élève commet cette erreur : Dit que c'est la chaleur du Soleil qui libère les électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__001`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q2__000`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__001`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q3__000`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil = h·c/Egap.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__001`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q4__000`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q5__000`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél / Preçue (puissance utile sur puissance reçue).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `installation-d-un-panneau-routier__Q5__001`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q6__000`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pél = Umax·Imax et Preçue = Ps·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__001`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Inclut l'épaisseur dans la surface.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %, conforme.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `installation-d-un-panneau-routier__Q7__001`
Question Q7 (0,5 pt) : Nommer et décrire le principe physique du radar.
Corrigé (pour toi seulement) : Effet Doppler : lorsque l'émetteur et le récepteur sont en mouvement relatif, la fréquence reçue diffère de la fréquence émise (plus élevée s'ils se rapprochent, plus faible s'ils s'éloignent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Décalage de fréquence dû au mouvement relatif source/récepteur.

### Fiche `installation-d-un-panneau-routier__Q8__000`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : rapprochement / λ apparente plus courte.

### Fiche `installation-d-un-panneau-routier__Q8__001`
Question Q8 (0,5 pt) : Indiquer, en justifiant, si la fréquence reçue est inférieure, égale ou supérieure à la fréquence émise.
Corrigé (pour toi seulement) : Le véhicule s'approche : la fréquence reçue est supérieure à la fréquence émise (longueur d'onde apparente réduite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue supérieure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : rapprochement / λ apparente plus courte.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `installation-d-un-panneau-routier__Q9__000`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 25 km/h : le panneau s'allume.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.

### Fiche `installation-d-un-panneau-routier__Q9__001`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 25 km/h : le panneau s'allume.

---
## Exercice : L'acide azélaïque dans les cosmétiques
Contexte et données : Acide azélaïque HOOC–(CH2)7–COOH : diacide faible AH2, pKa1 = 4,55, pKa2 = 5,50. Nomenclature : nonane = 9 carbones ; acide carboxylique « acide …oïque » ; préfixe di pour 2 groupes identiques. pH de la peau ≈ 4,7. Sérum annoncé à 10 % en masse : flacon de 30,0 mL dilué dans une fiole de 100,0 mL ; Va = 10,0 mL de solution diluée titrés par la soude Cb = 0,200 mol/L ; AH2 + 2HO− → A^2− + 2H2O ; VE = 17,3 mL (méthode des tangentes). dsérum = 1,03 ; ρeau = 1,00 g/mL ; M = 188,2 g/mol ; u(w) = 0,4 %.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__000`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comptage de 9 carbones (COOH compris).
    → à la place, l'élève commet cette erreur : Compte 7 carbones (heptane).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide nonanedioïque.
    → à la place, l'élève commet cette erreur : Oublie le préfixe di.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__001`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comptage de 9 carbones (COOH compris).
    → à la place, l'élève commet cette erreur : Compte 7 carbones (heptane).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__000`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__001`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre AH2 / AH− / A^2−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__000`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AH−.
    → à la place, l'élève commet cette erreur : Répond AH2.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__001`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 17,3 mL (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : VE lu au pH = 7.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = Cb·VE·M/2.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__000`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse du sérum ≈ 30,9 g (densité).
    → à la place, l'élève commet cette erreur : Divise par 30,0 mL (oublie la densité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 10,5 %.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Conclut non conforme car 10,5 ≠ 10.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__001`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse du sérum ≈ 30,9 g (densité).
    → à la place, l'élève commet cette erreur : Divise par 30,0 mL (oublie la densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Conclut non conforme car 10,5 ≠ 10.
