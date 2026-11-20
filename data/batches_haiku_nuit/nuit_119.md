# Lot 119 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_119.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Les pluies acides
Contexte et données : M(CaCO3) = 100,1 g/mol ; M(SO2) = 64,1 g/mol ; R = 8,31 J·K^−1·mol^−1 ; c° = 1 mol/L. Pluie non polluée : pH ≈ 5,6 ; [CO2(aq)] = 1,3×10^−5 mol/L à l'équilibre. Figure 1 (distribution) : les courbes de CO2(aq) et HCO3− se croisent à pH ≈ 6,3–6,4. Acide nitrique : solution commerciale c0 = 15,2 mol/L diluée 400 fois pour obtenir 2,00 L ; pH mesuré : 1,42. Simulation : fiole de 330 mL avec 50 mL d'acide chlorhydrique (volume de gaz 280 mL), T = 295 K, 2,0 g de CaCO3. Expérience 1 : HCl à 1,0×10^−1 mol/L, CaCO3 en poudre, t1/2 à déterminer ; expérience 2 : 2,0×10^−1 mol/L, poudre, t1/2 = 80 s ; expérience 3 : 2,0×10^−1 mol/L, morceaux, t1/2 = 1,6×10^3 s. CaCO3 + 2H3O+ → CO2(g) + Ca2+ + 3H2O, totale ; pCO2 = n·R·T/V. Figure 3 (expérience 1) : pCO2 tend vers 2,2×10^4 Pa ; pCO2 = 1,1×10^4 Pa à t ≈ 250 s. Normes SO2 : objectif de qualité 50 µg/m³ (moyenne annuelle) ; valeur limite 125 µg/m³ (moyenne journalière) ; seuil d'information 300 µg/m³ (moyenne horaire). 18,5 m³ d'air barbotés pendant 7 jours dans H2O2 (en excès) : H2O2 + SO2 + 2H2O → 2H3O+ + SO4^2− ; titrage par la soude cb = 1,0×10^−2 mol/L, VE = 4,0 mL.

### Fiche `les-pluies-acides-2__Q7__016`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q7__017`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CaCO3) ≈ 2,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H3O+ limitant (coefficient 2).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q8__002`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
    → à la place, l'élève commet cette erreur : V en mL ou en L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n ≈ 2,5×10^−3 mol : transformation totale.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `les-pluies-acides-2__Q8__003`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 280×10^−6 m³.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n ≈ 2,5×10^−3 mol : transformation totale.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q8__004`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__005`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
    → à la place, l'élève commet cette erreur : V en mL ou en L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n ≈ 2,5×10^−3 mol : transformation totale.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q8__006`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = pV/(RT).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 280×10^−6 m³.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__007`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = pV/(RT).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 280×10^−6 m³.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__008`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = pV/(RT).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 280×10^−6 m³.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__009`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
    → à la place, l'élève commet cette erreur : V en mL ou en L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__010`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : p ≈ 2,2×10^4 Pa.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n ≈ 2,5×10^−3 mol : transformation totale.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `les-pluies-acides-2__Q8__011`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : p ≈ 2,2×10^4 Pa.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n ≈ 2,5×10^−3 mol : transformation totale.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q8__012`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = pV/(RT).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 280×10^−6 m³.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__013`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : p ≈ 2,2×10^4 Pa.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
    → à la place, l'élève commet cette erreur : Utilise 330 mL.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__014`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = pV/(RT).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 280×10^−6 m³.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__015`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__016`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n ≈ 2,5×10^−3 mol : transformation totale.

### Fiche `les-pluies-acides-2__Q8__017`
Question Q8 (1 pt) : Estimer la quantité de CO2 réellement présente dans l'état final de l'expérience 1. Commenter.
Corrigé (pour toi seulement) : pfinal ≈ 2,2×10^4 Pa ; n = pV/(RT) = 2,2×10^4×280×10^−6/(8,31×295) ≈ 2,5×10^−3 mol = n max : transformation totale.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : p ≈ 2,2×10^4 Pa.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = pV/(RT).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 280×10^−6 m³.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n ≈ 2,5×10^−3 mol : transformation totale.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `les-pluies-acides-2__Q9__002`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__003`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité p–x : chercher pfinal/2.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 250 s.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `les-pluies-acides-2__Q9__004`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité p–x : chercher pfinal/2.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__005`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 250 s.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `les-pluies-acides-2__Q9__006`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité p–x : chercher pfinal/2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__007`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__008`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 250 s.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `les-pluies-acides-2__Q9__009`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__010`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__011`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité p–x : chercher pfinal/2.
    → à la place, l'élève commet cette erreur : Prend la moitié de la durée de l'expérience.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 250 s.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `les-pluies-acides-2__Q9__012`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__013`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__014`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__015`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

### Fiche `les-pluies-acides-2__Q9__016`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité p–x : chercher pfinal/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 250 s.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `les-pluies-acides-2__Q9__017`
Question Q9 (0,5 pt) : Estimer t1/2 de l'expérience 1 en expliquant la démarche.
Corrigé (pour toi seulement) : p proportionnelle à n(CO2), donc à x : à t1/2, p = pfinal/2 = 1,1×10^4 Pa, lu à t ≈ 250 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité p–x : chercher pfinal/2.
    → à la place, l'élève commet cette erreur : Prend la moitié de la durée de l'expérience.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 250 s.

---
## Exercice : Mesure de l'épaisseur d'un film alimentaire
Contexte et données : Condensateur plan : C = ε0·εr·S/e, ε0 = 8,85×10^−12 F/m ; εr(film) = 2,3 ; εr(air) = 1,0 ; épaisseur de référence du film 7,6 µm ; compatibilité |x − xref|/u(x). Armatures en aluminium de 21 cm × 28 cm séparées par une couche de film. Circuit : R = 1,00 kΩ, E = 4,9 V, interrupteur fermé à t = 0. Figure 3 : uC croît vers 4,9 V et vaut 3,1 V à t ≈ 70 µs. Valeur moyenne mesurée : C = 69,8 nF ; u(efilm) = 1,0 µm. Modèle avec couche d'air : C' = ε0·S/(eair/εr,air + efilm/εr,film). Pesée : rouleau de 29 cm × 30 m, ρfilm = 1,25×10^3 kg/m³, mfilm = 70,56 g. Interférométrie : ordre p = δ/λ ; relation 1 : p = β·efilm/λ + ½ ; figure 6b : spectre de la lumière captée présentant des maxima d'intensité ; figure 7 : p en fonction de 1/λ, droite modélisée par p = 22 443×(1/λ) + 0,51 (λ en nm) ; β = 3,02.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__002`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions g → kg, cm → m.
    → à la place, l'élève commet cette erreur : Masse laissée en g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__003`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = m/(ρ·ℓ·L).
    → à la place, l'élève commet cette erreur : e = ρ·ℓ·L/m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions g → kg, cm → m.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,5 µm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__004`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions g → kg, cm → m.
    → à la place, l'élève commet cette erreur : Masse laissée en g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,5 µm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__005`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = m/(ρ·ℓ·L).
    → à la place, l'élève commet cette erreur : e = ρ·ℓ·L/m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions g → kg, cm → m.
    → à la place, l'élève commet cette erreur : Masse laissée en g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__006`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = m/(ρ·ℓ·L).
    → à la place, l'élève commet cette erreur : e = ρ·ℓ·L/m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__007`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions g → kg, cm → m.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,5 µm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__008`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__009`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = m/(ρ·ℓ·L).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,5 µm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__010`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__011`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = m/(ρ·ℓ·L).
    → à la place, l'élève commet cette erreur : e = ρ·ℓ·L/m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,5 µm.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__012`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__013`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,5 µm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__014`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = m/(ρ·ℓ·L).
    → à la place, l'élève commet cette erreur : e = ρ·ℓ·L/m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__015`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions g → kg, cm → m.
    → à la place, l'élève commet cette erreur : Masse laissée en g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__016`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 6,5 µm.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__017`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = m/(ρ·ℓ·L).
    → à la place, l'élève commet cette erreur : e = ρ·ℓ·L/m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.
