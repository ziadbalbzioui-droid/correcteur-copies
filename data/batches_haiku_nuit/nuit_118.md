# Lot 118 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_118.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `les-pluies-acides-2__Q4__014`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__015`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__016`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = √(KA·[CO2]).
    → à la place, l'élève commet cette erreur : Oublie la racine carrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH ≈ 5,6.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `les-pluies-acides-2__Q4__017`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q5__002`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__003`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = V1/400.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5,00 mL.
    → à la place, l'élève commet cette erreur : Calcule 0,5 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée de 2,00 L.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `les-pluies-acides-2__Q5__004`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__005`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__006`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = V1/400.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5,00 mL.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée de 2,00 L.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `les-pluies-acides-2__Q5__007`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = V1/400.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5,00 mL.
    → à la place, l'élève commet cette erreur : Calcule 0,5 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée de 2,00 L.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `les-pluies-acides-2__Q5__008`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__009`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__010`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = V1/400.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5,00 mL.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée de 2,00 L.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `les-pluies-acides-2__Q5__011`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__012`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__013`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = V1/400.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__014`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__015`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__016`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = V1/400.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée de 2,00 L.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `les-pluies-acides-2__Q5__017`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = V1/400.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5,00 mL.
    → à la place, l'élève commet cette erreur : Calcule 0,5 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée de 2,00 L.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `les-pluies-acides-2__Q6__002`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide fort : réaction totale, [H3O+] = c.
    → à la place, l'élève commet cette erreur : Pas d'hypothèse explicite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : c = 3,8×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH calculé 1,42 = pH mesuré.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q6__003`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c = 3,8×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__004`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c = 3,8×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__005`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : c = 3,8×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__006`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide fort : réaction totale, [H3O+] = c.
    → à la place, l'élève commet cette erreur : Pas d'hypothèse explicite.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c = 3,8×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Utilise c0 sans dilution (pH négatif).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH calculé 1,42 = pH mesuré.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `les-pluies-acides-2__Q6__007`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : c = 3,8×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__008`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c = 3,8×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Utilise c0 sans dilution (pH négatif).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__009`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide fort : réaction totale, [H3O+] = c.
    → à la place, l'élève commet cette erreur : Pas d'hypothèse explicite.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c = 3,8×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH calculé 1,42 = pH mesuré.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `les-pluies-acides-2__Q6__010`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : c = 3,8×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__011`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide fort : réaction totale, [H3O+] = c.
    → à la place, l'élève commet cette erreur : Pas d'hypothèse explicite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : c = 3,8×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__012`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide fort : réaction totale, [H3O+] = c.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : c = 3,8×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__013`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c = 3,8×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__014`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c = 3,8×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Utilise c0 sans dilution (pH négatif).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH calculé 1,42 = pH mesuré.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `les-pluies-acides-2__Q6__015`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c = 3,8×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Utilise c0 sans dilution (pH négatif).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__016`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide fort : réaction totale, [H3O+] = c.
    → à la place, l'élève commet cette erreur : Pas d'hypothèse explicite.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : c = 3,8×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH calculé 1,42 = pH mesuré.

### Fiche `les-pluies-acides-2__Q6__017`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : c = 3,8×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH calculé 1,42 = pH mesuré.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `les-pluies-acides-2__Q7__002`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CO2)max = 2,5×10^−3 mol.

### Fiche `les-pluies-acides-2__Q7__003`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H3O+) = 5,0×10^−3 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H3O+ limitant (coefficient 2).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q7__004`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CaCO3) ≈ 2,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q7__005`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CaCO3) ≈ 2,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H3O+) = 5,0×10^−3 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CO2)max = 2,5×10^−3 mol.

### Fiche `les-pluies-acides-2__Q7__006`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CO2)max = 2,5×10^−3 mol.

### Fiche `les-pluies-acides-2__Q7__007`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CaCO3) ≈ 2,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Prend CaCO3 comme limitant.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q7__008`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `les-pluies-acides-2__Q7__009`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CaCO3) ≈ 2,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H3O+) = 5,0×10^−3 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q7__010`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CaCO3) ≈ 2,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H3O+) = 5,0×10^−3 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q7__011`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H3O+) = 5,0×10^−3 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H3O+ limitant (coefficient 2).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CO2)max = 2,5×10^−3 mol.

### Fiche `les-pluies-acides-2__Q7__012`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CaCO3) ≈ 2,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H3O+) = 5,0×10^−3 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `les-pluies-acides-2__Q7__013`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CaCO3) ≈ 2,0×10^−2 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q7__014`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H3O+ limitant (coefficient 2).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(CO2)max = 2,5×10^−3 mol.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q7__015`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H3O+) = 5,0×10^−3 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H3O+ limitant (coefficient 2).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CO2)max = 2,5×10^−3 mol.
