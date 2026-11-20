# Lot 08 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_08.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-lessive-de-cendre__Q6__000`
Question Q6 (0,5 pt) : Écrire les demi-équations acido-basiques et justifier l'équation support du titrage CO3^2− + 2H3O+ → H2CO3 + 2H2O.
Corrigé (pour toi seulement) : CO3^2− + H+ = HCO3− ; HCO3− + H+ = H2CO3 ; H3O+ = H2O + H+. Deux étapes : CO3^2− + H3O+ → HCO3− + H2O puis HCO3− + H3O+ → H2CO3 + H2O ; leur somme donne l'équation support.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples du carbonate et de l'eau.
    → à la place, l'élève commet cette erreur : Écrit les demi-équations avec des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison justifiant l'équation globale.
    → à la place, l'élève commet cette erreur : Recopie l'équation sans justification.

### Fiche `la-lessive-de-cendre__Q7__000`
Question Q7 (0,75 pt) : Déterminer la concentration en ions carbonate de la lessive S0. (Résolution de problème.)
Corrigé (pour toi seulement) : À l'équivalence : n(H3O+) versé = 2·n(CO3^2−) ⇒ c1 = cA·Veq/(2·V1) = 5,00×10^−3×17,0/(2×10,0) ≈ 4,25×10^−3 mol/L. Dilution par 10 : c0 = 4,25×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence avec le facteur 2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c1 ≈ 4,25×10^−3 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : c0 = 10·c1 ≈ 4,25×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Oublie la dilution.

### Fiche `la-lessive-de-cendre__Q7__001`
Question Q7 (0,75 pt) : Déterminer la concentration en ions carbonate de la lessive S0. (Résolution de problème.)
Corrigé (pour toi seulement) : À l'équivalence : n(H3O+) versé = 2·n(CO3^2−) ⇒ c1 = cA·Veq/(2·V1) = 5,00×10^−3×17,0/(2×10,0) ≈ 4,25×10^−3 mol/L. Dilution par 10 : c0 = 4,25×10^−2 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c1 ≈ 4,25×10^−3 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : c0 = 10·c1 ≈ 4,25×10^−2 mol/L.

### Fiche `la-lessive-de-cendre__Q8__000`
Question Q8 (0,75 pt) : Déterminer un encadrement du volume de lessive de cendre à utiliser pour une eau dure. Commenter.
Corrigé (pour toi seulement) : 6,0×10^−3 ≤ n ≤ 1,0×10^−2 mol ; V = n/c0 ⇒ 0,14 L ≤ V ≤ 0,24 L. C'est plus que les 50 à 150 mL de lessive commerciale.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de quantité pour une eau dure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Entre 0,14 et 0,24 L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec la lessive commerciale (volume plus grand).

### Fiche `la-lessive-de-cendre__Q8__001`
Question Q8 (0,75 pt) : Déterminer un encadrement du volume de lessive de cendre à utiliser pour une eau dure. Commenter.
Corrigé (pour toi seulement) : 6,0×10^−3 ≤ n ≤ 1,0×10^−2 mol ; V = n/c0 ⇒ 0,14 L ≤ V ≤ 0,24 L. C'est plus que les 50 à 150 mL de lessive commerciale.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle de quantité pour une eau dure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Entre 0,14 et 0,24 L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec la lessive commerciale (volume plus grand).

---
## Exercice : La physique au service du vigneron
Contexte et données : Partie 1, capteur de niveau capacitif : une tige conductrice isolée trempe dans le jus conducteur et forme un condensateur plan. Montage de laboratoire : feuille d'aluminium de largeur ℓ = 41 cm, isolant d'épaisseur e = 80 µm, contact avec le liquide sur une hauteur h. SC = h·ℓ ; C = ε·SC/e. Circuit de charge : E = 5,0 V, R = 6,0×10^6 Ω, condensateur initialement déchargé, interrupteur basculé en position 2 à t = 0. Lectures : figure 5, uC atteint 0,63×E = 3,15 V à t ≈ 0,11 s ; figure 6, droite C(h) : C = 18 nF correspond à h = 12 cm. Partie 2 : θjus = 18 °C ; θext = 22 °C ; cuve V = 2 m³, S = 9 m² ; PF = 0,127·mjus (W, kg) ; ΦP = A·S·(θext − θjus), A = 12 W·m^−2·K^−1 ; ρjus = 1 090 kg/m³ ; CJ·Δθ = (ΦP + P + PF)·Δt. Partie 3, mustimètre : poussée d'Archimède πA = ρ·V·g ; m0 = 55 g ; tube large immergé V0 = 49 mL ; tube fin de section ST = 5×10^−5 m², hauteur immergée hT ; plage de mesure hT de 1 cm à 14 cm.

### Fiche `la-physique-au-service-du-vigneron__Q10__000`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Cite des frottements.

### Fiche `la-physique-au-service-du-vigneron__Q10__001`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une réaction du support.

### Fiche `la-physique-au-service-du-vigneron__Q11__001`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : P = πA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
    → à la place, l'élève commet cette erreur : Oublie le volume V0 du tube large.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale de hT.
    → à la place, l'élève commet cette erreur : Erreur de signe sur le terme V0/ST.

### Fiche `la-physique-au-service-du-vigneron__Q12__000`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
    → à la place, l'élève commet cette erreur : Argument « le liquide est plus léger donc l'objet est plus lourd » sans lien avec la formule.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT augmente : le mustimètre s'enfonce.

### Fiche `la-physique-au-service-du-vigneron__Q13__000`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
    → à la place, l'élève commet cette erreur : Utilise hT = 1 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__001`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q14__000`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
    → à la place, l'élève commet cette erreur : Dit que le mustimètre remonte.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__001`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
    → à la place, l'élève commet cette erreur : Dit que le mustimètre remonte.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q1__000`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Dit que le liquide doit être isolant pour séparer les armatures.

### Fiche `la-physique-au-service-du-vigneron__Q2__000`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Affirme sans utiliser la relation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q2__001`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Affirme sans utiliser la relation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C augmente avec h.
    → à la place, l'élève commet cette erreur : Conclut que C diminue.

### Fiche `la-physique-au-service-du-vigneron__Q3__000`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison et forme finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__001`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison et forme finale.

### Fiche `la-physique-au-service-du-vigneron__Q4__000`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = E.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale uC(0) = 0 ⇒ A = −E.

### Fiche `la-physique-au-service-du-vigneron__Q4__001`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = E.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Prend A = E (oubli de la condition initiale).

### Fiche `la-physique-au-service-du-vigneron__Q5__000`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R ≈ 18 nF.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__001`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = 0,63·E ≈ 3,15 V.
    → à la place, l'élève commet cette erreur : Utilise 37 % de E (méthode de la décharge).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 0,11 s.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q6__001`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q7__000`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΦP ≈ 432 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.

### Fiche `la-physique-au-service-du-vigneron__Q8__000`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Divise par 0,127.

### Fiche `la-physique-au-service-du-vigneron__Q8__001`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mjus = ρ·V = 2 180 kg.
    → à la place, l'élève commet cette erreur : Prend mjus = 2 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-physique-au-service-du-vigneron__Q9__000`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = −ΦP − PF.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe : l'échangeur refroidit le jus.

### Fiche `la-physique-au-service-du-vigneron__Q9__001`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : P = ΦP + PF (signe positif, l'échangeur « chauffe »).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe : l'échangeur refroidit le jus.

---
## Exercice : La physique s'invite sur un terrain de rugby
Contexte et données : Chandelle au rugby : ballon assimilé à un point G, référentiel terrestre galiléen, axes (Ox, Oz) avec Oz vers le haut, frottements négligés. g = 9,81 m/s² ; v0 = 20,5 m/s (l'énoncé écrit km/h par erreur ; le corrigé utilise m/s) ; h = 90 cm ; α = 70°. Le joueur récupère le ballon à t = 3,82 s. Julien Marchand sprinte à 25,7 km/h en moyenne. Programme Python : ligne 8, m = 0.440 (kg) ; ligne 9, g = 9.81 ; ligne 26, … = (vx**2 + vz**2)**(1/2) ; ligne 27, … = 0.5 * m * v**2 ; lignes 28 (Ep) et 29 (Em) à compléter, avec Ep = 0 si z = 0. Figure 3 : courbe 1 constante ; courbe 2 faible au départ, maximale au sommet ; courbe 3 élevée au départ, minimale au sommet. Le ballon est récupéré à 2,90 m d'altitude.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__000`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em constante, donc frottements non pris en compte.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__001`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em constante, donc frottements non pris en compte.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__000`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de l'énergie mécanique entre les deux états.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 19,5 m/s ≈ 70 km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__000`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton citée et appliquée (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q1__001`
Question Q1 (0,5 pt) : En précisant la loi utilisée, exprimer ax(t) et az(t).
Corrigé (pour toi seulement) : 2e loi de Newton (système {ballon}, référentiel galiléen, poids seul) : a = g ⇒ ax = 0 ; az = −g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton citée et appliquée (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; az = −g.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__000`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a avec les conditions initiales sur v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q2__001`
Question Q2 (0,75 pt) : Montrer que x(t) = v0·cos(α)·t et z(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0 cos α, vz = −gt + v0 sin α ; puis x = v0 cos α·t, z = −½gt² + v0 sin α·t + h avec x(0) = 0, z(0) = h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a avec les conditions initiales sur v.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales x(0) = 0, z(0) = h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__000`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Résoudre l'équation du second degré z(t) = 0.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0 (quelques cm), calculatrice en degrés.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__001`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0 (quelques cm), calculatrice en degrés.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__000`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2,9 m.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : h = 90.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__001`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2,9 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h converti en m (0,90) et unité.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__000`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparer à la vitesse horizontale du ballon.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__001`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparer à la vitesse horizontale du ballon.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__000`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__001`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : Répond 9,81.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__000`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 26 : norme de la vitesse.
    → à la place, l'élève commet cette erreur : Ligne 26 : « accélération ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 27 : énergie cinétique.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q7__001`
Question Q7 (0,5 pt) : Identifier les grandeurs calculées aux lignes 26 et 27.
Corrigé (pour toi seulement) : Ligne 26 : norme de la vitesse v = √(vx² + vz²) ; ligne 27 : énergie cinétique Ec = ½mv².
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ligne 26 : norme de la vitesse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ligne 27 : énergie cinétique.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__000`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q8__001`
Question Q8 (0,75 pt) : Compléter les lignes 27, 28 et 29 du programme.
Corrigé (pour toi seulement) : Ec = 0.5 * m * v**2 ; Ep = m * g * z ; Em = Ec + Ep
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = 0.5*m*v**2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ep = m*g*z.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep.
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q9__000`
Question Q9 (0,5 pt) : Attribuer, en justifiant, la nature de l'énergie de chaque courbe de la figure 3.
Corrigé (pour toi seulement) : Courbe 1 constante : Em (pas de frottement). Courbe 2 faible au départ (altitude faible) : Ep. Courbe 3 élevée au départ (vitesse grande) : Ec.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 1 = Em (constante).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe 2 = Ep, courbe 3 = Ec, justifiées.

---
## Exercice : La viscosité du glycérol
Contexte et données : Bille métallique de masse m et de rayon R lâchée sans vitesse initiale dans un fluide ; axe Oz vertical vers le bas. Forces : poids P ; poussée d'Archimède A, verticale vers le haut, A = ρF·VF·g ; frottement F, vertical vers le haut, F = k·v. Référentiel terrestre galiléen. Solution admise : v = vlim·(1 − e^(−t/τ)), τ = m/k. Autre expression : k = 6π·η·R. Données : m = 3,30×10^−5 kg ; Vbille = 4,19×10^−9 m³ ; R = 1,00×10^−3 m ; ρglycérol = 1 260 kg/m³ ; g = 9,81 m/s² ; L = 5,0×10^−1 m ; expérience 1 : Δt = 50,9 s. Document 3 (η en kg·m^−1·s^−1) : 1,47 ; 1,50 ; 1,48 ; 1,45 ; 1,52 ; 1,46. u(moyenne) = σn−1/√N ; σn−1 = 2,6×10^−2 ; ηref = 1,49 ; compatibilité : |X − Xref|/u(X).

### Fiche `la-viscosite-du-glycerol__Q10__000`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil (2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.

### Fiche `la-viscosite-du-glycerol__Q10__001`
Question Q10 (0,75 pt) : Conclure sur la fiabilité du viscosimètre du lycée (ηref = 1,49).
Corrigé (pour toi seulement) : z = |1,48 − 1,49|/0,02 = 0,5 < 2 : mesure compatible avec la référence, viscosimètre fiable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |η̄ − ηref|/u ≈ 0,5 (ou ≈ 0,9 avec u = 0,011).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil (2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesures fiables / compatibles.
