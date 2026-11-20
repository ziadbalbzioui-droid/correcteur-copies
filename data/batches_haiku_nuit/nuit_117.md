# Lot 117 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_117.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `les-pluies-acides-2__Q1__012`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO2 + 2H2O ⇄ HCO3− + H3O+.
    → à la place, l'élève commet cette erreur : Équation non équilibrée en H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formation de H3O+, donc acidité.

### Fiche `les-pluies-acides-2__Q1__013`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO2 + 2H2O ⇄ HCO3− + H3O+.
    → à la place, l'élève commet cette erreur : Équation non équilibrée en H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formation de H3O+, donc acidité.

### Fiche `les-pluies-acides-2__Q1__014`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `les-pluies-acides-2__Q1__015`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `les-pluies-acides-2__Q1__016`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `les-pluies-acides-2__Q1__017`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formation de H3O+, donc acidité.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `les-pluies-acides-2__Q2__002`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Utilise l'intersection HCO3−/CO3^2−.

### Fiche `les-pluies-acides-2__Q2__003`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `les-pluies-acides-2__Q2__004`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Utilise l'intersection HCO3−/CO3^2−.

### Fiche `les-pluies-acides-2__Q2__005`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Utilise l'intersection HCO3−/CO3^2−.

### Fiche `les-pluies-acides-2__Q2__006`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes CO2/HCO3− vers 6,3–6,4.

### Fiche `les-pluies-acides-2__Q2__007`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `les-pluies-acides-2__Q2__008`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Utilise l'intersection HCO3−/CO3^2−.

### Fiche `les-pluies-acides-2__Q2__009`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Utilise l'intersection HCO3−/CO3^2−.

### Fiche `les-pluies-acides-2__Q2__010`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.

### Fiche `les-pluies-acides-2__Q2__011`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes CO2/HCO3− vers 6,3–6,4.

### Fiche `les-pluies-acides-2__Q2__012`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes CO2/HCO3− vers 6,3–6,4.

### Fiche `les-pluies-acides-2__Q2__013`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes CO2/HCO3− vers 6,3–6,4.

### Fiche `les-pluies-acides-2__Q2__014`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes CO2/HCO3− vers 6,3–6,4.

### Fiche `les-pluies-acides-2__Q2__015`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Utilise l'intersection HCO3−/CO3^2−.

### Fiche `les-pluies-acides-2__Q2__016`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Utilise l'intersection HCO3−/CO3^2−.

### Fiche `les-pluies-acides-2__Q2__017`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Concentrations égales ⇒ pH = pKA.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes CO2/HCO3− vers 6,3–6,4.
    → à la place, l'élève commet cette erreur : Utilise l'intersection HCO3−/CO3^2−.

### Fiche `les-pluies-acides-2__Q3__002`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q3__003`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q3__004`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HCO3−] = [H3O+] (stœchiométrie).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q3__005`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HCO3−] = [H3O+] (stœchiométrie).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q3__006`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de KA, puis substitution.
    → à la place, l'élève commet cette erreur : KA inversée.

### Fiche `les-pluies-acides-2__Q3__007`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de KA, puis substitution.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `les-pluies-acides-2__Q3__008`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HCO3−] = [H3O+] (stœchiométrie).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q3__009`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q3__010`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HCO3−] = [H3O+] (stœchiométrie).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de KA, puis substitution.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `les-pluies-acides-2__Q3__011`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de KA, puis substitution.
    → à la place, l'élève commet cette erreur : KA inversée.

### Fiche `les-pluies-acides-2__Q3__012`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q3__013`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q3__014`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HCO3−] = [H3O+] (stœchiométrie).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de KA, puis substitution.
    → à la place, l'élève commet cette erreur : KA inversée.

### Fiche `les-pluies-acides-2__Q3__015`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q3__016`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HCO3−] = [H3O+] (stœchiométrie).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de KA, puis substitution.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `les-pluies-acides-2__Q3__017`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HCO3−] = [H3O+] (stœchiométrie).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q4__002`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = √(KA·[CO2]).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__003`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] ≈ 2,6×10^−6 mol/L.
    → à la place, l'élève commet cette erreur : Utilise KA = 6,4 au lieu de 10^−6,4.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__004`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = √(KA·[CO2]).
    → à la place, l'élève commet cette erreur : Oublie la racine carrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] ≈ 2,6×10^−6 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__005`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__006`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__007`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH ≈ 5,6.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `les-pluies-acides-2__Q4__008`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__009`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__010`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = √(KA·[CO2]).
    → à la place, l'élève commet cette erreur : Oublie la racine carrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] ≈ 2,6×10^−6 mol/L.
    → à la place, l'élève commet cette erreur : Utilise KA = 6,4 au lieu de 10^−6,4.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__011`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = √(KA·[CO2]).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__012`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__013`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH ≈ 5,6.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
