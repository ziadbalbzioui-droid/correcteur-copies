# Lot 116 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_116.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `les-pluies-acides-2__Q10__010`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien avec la dégradation des bâtiments.

### Fiche `les-pluies-acides-2__Q10__011`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison de deux expériences ne différant que par un paramètre.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur identifié (concentration ou surface de contact).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien avec la dégradation des bâtiments.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q10__012`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison de deux expériences ne différant que par un paramètre.
    → à la place, l'élève commet cette erreur : Compare les expériences 1 et 3 (deux paramètres changent).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur identifié (concentration ou surface de contact).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien avec la dégradation des bâtiments.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `les-pluies-acides-2__Q10__013`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur identifié (concentration ou surface de contact).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien avec la dégradation des bâtiments.

### Fiche `les-pluies-acides-2__Q10__014`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison de deux expériences ne différant que par un paramètre.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Cite la température (non étudiée).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien avec la dégradation des bâtiments.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q10__015`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Cite la température (non étudiée).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien avec la dégradation des bâtiments.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q10__016`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison de deux expériences ne différant que par un paramètre.
    → à la place, l'élève commet cette erreur : Compare les expériences 1 et 3 (deux paramètres changent).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien avec la dégradation des bâtiments.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q10__017`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur identifié (concentration ou surface de contact).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien avec la dégradation des bâtiments.

### Fiche `les-pluies-acides-2__Q11__002`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__003`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = n(H3O+)/2.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `les-pluies-acides-2__Q11__004`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__005`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__006`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__007`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__008`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__009`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__010`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = n(H3O+)/2.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `les-pluies-acides-2__Q11__011`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__012`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__013`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = n(H3O+)/2.
    → à la place, l'élève commet cette erreur : n(SO2) = 2·n(H3O+).

### Fiche `les-pluies-acides-2__Q11__014`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = n(H3O+)/2.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `les-pluies-acides-2__Q11__015`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = n(H3O+)/2.
    → à la place, l'élève commet cette erreur : n(SO2) = 2·n(H3O+).

### Fiche `les-pluies-acides-2__Q11__016`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q11__017`
Question Q11 (0,5 pt) : Déterminer la relation entre n(SO2) et n(H3O+) dans la solution Sa.
Corrigé (pour toi seulement) : 1 SO2 donne 2 H3O+ : n(SO2) = n(H3O+)/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = n(H3O+)/2.

### Fiche `les-pluies-acides-2__Q12__002`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équivalence : n(H3O+) = cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = 2,0×10^−5 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : cm ≈ 69 µg/m³.
    → à la place, l'élève commet cette erreur : Erreur de conversion g → µg.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux normes (> 50, < 125).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critique des hypothèses (absorption totale, moyenne sur 7 jours).
    → à la place, l'élève commet cette erreur : Aucune critique.

### Fiche `les-pluies-acides-2__Q12__003`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équivalence : n(H3O+) = cb·VE.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = 2,0×10^−5 mol.
    → à la place, l'élève commet cette erreur : Oublie la division par 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : cm ≈ 69 µg/m³.
    → à la place, l'élève commet cette erreur : Erreur de conversion g → µg.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux normes (> 50, < 125).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critique des hypothèses (absorption totale, moyenne sur 7 jours).
    → à la place, l'élève commet cette erreur : Aucune critique.

### Fiche `les-pluies-acides-2__Q12__004`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équivalence : n(H3O+) = cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = 2,0×10^−5 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux normes (> 50, < 125).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critique des hypothèses (absorption totale, moyenne sur 7 jours).

### Fiche `les-pluies-acides-2__Q12__005`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équivalence : n(H3O+) = cb·VE.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = 2,0×10^−5 mol.
    → à la place, l'élève commet cette erreur : Oublie la division par 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(SO2) ≈ 1,3×10^−3 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux normes (> 50, < 125).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critique des hypothèses (absorption totale, moyenne sur 7 jours).
    → à la place, l'élève commet cette erreur : Aucune critique.

### Fiche `les-pluies-acides-2__Q12__006`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équivalence : n(H3O+) = cb·VE.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = 2,0×10^−5 mol.
    → à la place, l'élève commet cette erreur : Oublie la division par 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(SO2) ≈ 1,3×10^−3 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : cm ≈ 69 µg/m³.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux normes (> 50, < 125).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critique des hypothèses (absorption totale, moyenne sur 7 jours).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q12__007`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équivalence : n(H3O+) = cb·VE.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = 2,0×10^−5 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : cm ≈ 69 µg/m³.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux normes (> 50, < 125).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critique des hypothèses (absorption totale, moyenne sur 7 jours).

### Fiche `les-pluies-acides-2__Q12__008`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équivalence : n(H3O+) = cb·VE.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = 2,0×10^−5 mol.
    → à la place, l'élève commet cette erreur : Oublie la division par 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(SO2) ≈ 1,3×10^−3 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux normes (> 50, < 125).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critique des hypothèses (absorption totale, moyenne sur 7 jours).

### Fiche `les-pluies-acides-2__Q12__009`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équivalence : n(H3O+) = cb·VE.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = 2,0×10^−5 mol.
    → à la place, l'élève commet cette erreur : Oublie la division par 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux normes (> 50, < 125).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critique des hypothèses (absorption totale, moyenne sur 7 jours).

### Fiche `les-pluies-acides-2__Q12__010`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équivalence : n(H3O+) = cb·VE.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = 2,0×10^−5 mol.
    → à la place, l'élève commet cette erreur : Oublie la division par 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(SO2) ≈ 1,3×10^−3 g.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : cm ≈ 69 µg/m³.
    → à la place, l'élève commet cette erreur : Erreur de conversion g → µg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux normes (> 50, < 125).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critique des hypothèses (absorption totale, moyenne sur 7 jours).
    → à la place, l'élève commet cette erreur : Aucune critique.

### Fiche `les-pluies-acides-2__Q12__011`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équivalence : n(H3O+) = cb·VE.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = 2,0×10^−5 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux normes (> 50, < 125).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critique des hypothèses (absorption totale, moyenne sur 7 jours).
    → à la place, l'élève commet cette erreur : Aucune critique.

### Fiche `les-pluies-acides-2__Q12__012`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équivalence : n(H3O+) = cb·VE.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = 2,0×10^−5 mol.
    → à la place, l'élève commet cette erreur : Oublie la division par 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : cm ≈ 69 µg/m³.
    → à la place, l'élève commet cette erreur : Erreur de conversion g → µg.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux normes (> 50, < 125).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critique des hypothèses (absorption totale, moyenne sur 7 jours).

### Fiche `les-pluies-acides-2__Q12__013`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équivalence : n(H3O+) = cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = 2,0×10^−5 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(SO2) ≈ 1,3×10^−3 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux normes (> 50, < 125).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critique des hypothèses (absorption totale, moyenne sur 7 jours).
    → à la place, l'élève commet cette erreur : Aucune critique.

### Fiche `les-pluies-acides-2__Q12__014`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équivalence : n(H3O+) = cb·VE.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = 2,0×10^−5 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(SO2) ≈ 1,3×10^−3 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux normes (> 50, < 125).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critique des hypothèses (absorption totale, moyenne sur 7 jours).

### Fiche `les-pluies-acides-2__Q12__015`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équivalence : n(H3O+) = cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = 2,0×10^−5 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux normes (> 50, < 125).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critique des hypothèses (absorption totale, moyenne sur 7 jours).
    → à la place, l'élève commet cette erreur : Aucune critique.

### Fiche `les-pluies-acides-2__Q12__016`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équivalence : n(H3O+) = cb·VE.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(SO2) = 2,0×10^−5 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(SO2) ≈ 1,3×10^−3 g.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : cm ≈ 69 µg/m³.
    → à la place, l'élève commet cette erreur : Erreur de conversion g → µg.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux normes (> 50, < 125).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critique des hypothèses (absorption totale, moyenne sur 7 jours).

### Fiche `les-pluies-acides-2__Q12__017`
Question Q12 (1,5 pt) : Déterminer si l'air analysé respecte les normes en SO2. Commenter le protocole et les hypothèses. (Résolution de problème.)
Corrigé (pour toi seulement) : n(H3O+) = cb·VE = 1,0×10^−2×4,0×10^−3 = 4,0×10^−5 mol ; n(SO2) = 2,0×10^−5 mol ; m = 1,28×10^−3 g ; cm = 1,28×10^−3/18,5 ≈ 6,9×10^−5 g/m³ = 69 µg/m³ : supérieur à l'objectif annuel (50), inférieur à la valeur limite journalière (125). Hypothèses discutables : absorption totale du SO2, concentration constante sur 7 jours (des pics journaliers sont possibles).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équivalence : n(H3O+) = cb·VE.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(SO2) = 2,0×10^−5 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(SO2) ≈ 1,3×10^−3 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : cm ≈ 69 µg/m³.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux normes (> 50, < 125).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critique des hypothèses (absorption totale, moyenne sur 7 jours).

### Fiche `les-pluies-acides-2__Q1__002`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO2 + 2H2O ⇄ HCO3− + H3O+.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formation de H3O+, donc acidité.

### Fiche `les-pluies-acides-2__Q1__003`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formation de H3O+, donc acidité.

### Fiche `les-pluies-acides-2__Q1__004`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO2 + 2H2O ⇄ HCO3− + H3O+.
    → à la place, l'élève commet cette erreur : Équation non équilibrée en H.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `les-pluies-acides-2__Q1__005`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO2 + 2H2O ⇄ HCO3− + H3O+.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `les-pluies-acides-2__Q1__006`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO2 + 2H2O ⇄ HCO3− + H3O+.
    → à la place, l'élève commet cette erreur : Produit HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formation de H3O+, donc acidité.

### Fiche `les-pluies-acides-2__Q1__007`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `les-pluies-acides-2__Q1__008`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO2 + 2H2O ⇄ HCO3− + H3O+.
    → à la place, l'élève commet cette erreur : Produit HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `les-pluies-acides-2__Q1__009`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `les-pluies-acides-2__Q1__010`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `les-pluies-acides-2__Q1__011`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formation de H3O+, donc acidité.
