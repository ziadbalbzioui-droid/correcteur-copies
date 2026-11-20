# Lot 13 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_13.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `les-pluies-acides-2__Q1__000`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO2 + 2H2O ⇄ HCO3− + H3O+.
    → à la place, l'élève commet cette erreur : Équation non équilibrée en H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formation de H3O+, donc acidité.

### Fiche `les-pluies-acides-2__Q1__001`
Question Q1 (0,5 pt) : Écrire l'équation de la réaction entre le CO2 dissous et l'eau ; justifier que le CO2 rend les pluies acides.
Corrigé (pour toi seulement) : CO2(aq) + 2H2O ⇄ HCO3− + H3O+ : formation d'ions oxonium, donc acidité.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO2 + 2H2O ⇄ HCO3− + H3O+.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formation de H3O+, donc acidité.

### Fiche `les-pluies-acides-2__Q2__000`
Question Q2 (0,5 pt) : Vérifier avec la figure 1 que le pKA du couple CO2(aq)/HCO3− est voisin de 6,4.
Corrigé (pour toi seulement) : pH = pKA + log([HCO3−]/[CO2]) ; quand les deux concentrations sont égales, pH = pKA : intersection des courbes à pH ≈ 6,3–6,4.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes CO2/HCO3− vers 6,3–6,4.

### Fiche `les-pluies-acides-2__Q3__000`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HCO3−] = [H3O+] (stœchiométrie).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de KA, puis substitution.
    → à la place, l'élève commet cette erreur : KA inversée.

### Fiche `les-pluies-acides-2__Q3__001`
Question Q3 (0,5 pt) : Donner la relation entre [HCO3−] et [H3O+] à l'équilibre, puis montrer que KA = [H3O+]²/([CO2]·c°).
Corrigé (pour toi seulement) : Seule réaction : [HCO3−] = [H3O+]. KA = [HCO3−][H3O+]/([CO2]c°) = [H3O+]²/([CO2]c°).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [HCO3−] = [H3O+] (stœchiométrie).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression de KA, puis substitution.

### Fiche `les-pluies-acides-2__Q4__000`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q4__001`
Question Q4 (0,75 pt) : Retrouver que le pH de l'eau de pluie non polluée vaut 5,6.
Corrigé (pour toi seulement) : [H3O+] = √(KA·[CO2]·c°) = √(10^−6,3×1,3×10^−5) ≈ 2,6×10^−6 mol/L ⇒ pH = −log(2,6×10^−6) ≈ 5,6.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = √(KA·[CO2]).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] ≈ 2,6×10^−6 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 5,6.

### Fiche `les-pluies-acides-2__Q5__000`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = V1/400.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5,00 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q5__001`
Question Q5 (0,75 pt) : Indiquer la verrerie (avec volumes) pour préparer 2,00 L de solution S (dilution par 400).
Corrigé (pour toi seulement) : V0 = 2,00 L/400 = 5,00 mL : pipette jaugée de 5,00 mL et fiole jaugée de 2,00 L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = V1/400.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5,00 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée de 2,00 L.

### Fiche `les-pluies-acides-2__Q6__000`
Question Q6 (0,75 pt) : Déterminer si le pH mesuré (1,42) est cohérent avec un acide nitrique fort.
Corrigé (pour toi seulement) : Acide fort : [H3O+] = c1 = 15,2/400 = 3,8×10^−2 mol/L ⇒ pH = −log(3,8×10^−2) ≈ 1,42 : cohérent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide fort : réaction totale, [H3O+] = c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : c = 3,8×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Utilise c0 sans dilution (pH négatif).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH calculé 1,42 = pH mesuré.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `les-pluies-acides-2__Q7__000`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(H3O+) = 5,0×10^−3 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CO2)max = 2,5×10^−3 mol.

### Fiche `les-pluies-acides-2__Q7__001`
Question Q7 (1 pt) : Montrer que n(CO2)max = 2,5×10^−3 mol pour l'expérience 1.
Corrigé (pour toi seulement) : n(CaCO3) = 2,0/100,1 ≈ 2,0×10^−2 mol ; n(H3O+) = 0,10×0,050 = 5,0×10^−3 mol. xmax = min(2,0×10^−2 ; 5,0×10^−3/2) = 2,5×10^−3 mol (H3O+ limitant) ⇒ n(CO2)max = 2,5×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CaCO3) ≈ 2,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(H3O+) = 5,0×10^−3 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H3O+ limitant (coefficient 2).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(CO2)max = 2,5×10^−3 mol.

### Fiche `les-pluies-acides-2__Q8__001`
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

---
## Exercice : Mesure de l'épaisseur d'un film alimentaire
Contexte et données : Condensateur plan : C = ε0·εr·S/e, ε0 = 8,85×10^−12 F/m ; εr(film) = 2,3 ; εr(air) = 1,0 ; épaisseur de référence du film 7,6 µm ; compatibilité |x − xref|/u(x). Armatures en aluminium de 21 cm × 28 cm séparées par une couche de film. Circuit : R = 1,00 kΩ, E = 4,9 V, interrupteur fermé à t = 0. Figure 3 : uC croît vers 4,9 V et vaut 3,1 V à t ≈ 70 µs. Valeur moyenne mesurée : C = 69,8 nF ; u(efilm) = 1,0 µm. Modèle avec couche d'air : C' = ε0·S/(eair/εr,air + efilm/εr,film). Pesée : rouleau de 29 cm × 30 m, ρfilm = 1,25×10^3 kg/m³, mfilm = 70,56 g. Interférométrie : ordre p = δ/λ ; relation 1 : p = β·efilm/λ + ½ ; figure 6b : spectre de la lumière captée présentant des maxima d'intensité ; figure 7 : p en fonction de 1/λ, droite modélisée par p = 22 443×(1/λ) + 0,51 (λ en nm) ; β = 3,02.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__000`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q10__001`
Question Q10 (0,75 pt) : Calculer l'épaisseur du film par pesée (rouleau 29 cm × 30 m, 70,56 g, ρ = 1,25×10^3 kg/m³).
Corrigé (pour toi seulement) : m = ρ·e·ℓ·L ⇒ e = m/(ρ·ℓ·L) = 70,56×10^−3/(1,25×10^3×0,29×30) ≈ 6,5×10^−6 m = 6,5 µm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e = m/(ρ·ℓ·L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions g → kg, cm → m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 6,5 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q11__001`
Question Q11 (0,5 pt) : Préciser la relation entre δ et λ pour des interférences constructives.
Corrigé (pour toi seulement) : δ = k·λ (k entier).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q12__000`
Question Q12 (0,75 pt) : Préciser, sans calcul, le phénomène observé quand β·efilm/λ est entier.
Corrigé (pour toi seulement) : Alors p = entier + ½ : δ = (k + ½)λ, interférences destructives.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : p est demi-entier.
    → à la place, l'élève commet cette erreur : Oublie le terme ½.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = (k + ½)·λ.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interférences destructives.
    → à la place, l'élève commet cette erreur : Conclut constructives.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q12__001`
Question Q12 (0,75 pt) : Préciser, sans calcul, le phénomène observé quand β·efilm/λ est entier.
Corrigé (pour toi seulement) : Alors p = entier + ½ : δ = (k + ½)λ, interférences destructives.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : p est demi-entier.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = (k + ½)·λ.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interférences destructives.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q13__000`
Question Q13 (0,5 pt) : Expliquer l'origine des maxima d'intensité du spectre de la figure 6b.
Corrigé (pour toi seulement) : Longueurs d'onde pour lesquelles les interférences entre les rayons ① et ② sont constructives.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interférences constructives pour ces longueurs d'onde.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q13__001`
Question Q13 (0,5 pt) : Expliquer l'origine des maxima d'intensité du spectre de la figure 6b.
Corrigé (pour toi seulement) : Longueurs d'onde pour lesquelles les interférences entre les rayons ① et ② sont constructives.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interférences constructives pour ces longueurs d'onde.
    → à la place, l'élève commet cette erreur : Attribue les maxima au spectre de la source.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q14__000`
Question Q14 (0,75 pt) : Indiquer si les résultats de la figure 7 sont cohérents avec la relation 1.
Corrigé (pour toi seulement) : p est une fonction affine de 1/λ (p = 22 443/λ + 0,51) comme la relation 1 (pente β·efilm), avec une ordonnée à l'origine ≈ 0,5 = ½ : cohérent.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction affine de 1/λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine 0,51 ≈ ½.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q15__000`
Question Q15 (1 pt) : En déduire efilm (β = 3,02). Commenter.
Corrigé (pour toi seulement) : Identification : β·efilm = 22 443 nm ⇒ efilm = 22 443/3,02 ≈ 7,43×10^3 nm = 7,43 µm, beaucoup plus proche de 7,6 µm que les autres méthodes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : pente = β·efilm.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : efilm ≈ 7,4 µm.
    → à la place, l'élève commet cette erreur : Multiplie par β au lieu de diviser.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité cohérente (nm → µm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 7,6 µm et avec les autres méthodes.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__000`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm et i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise sous la forme demandée.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q1__001`
Question Q1 (1 pt) : Établir l'équation différentielle duC/dt + uC/τ = E/τ et donner l'expression de τ.
Corrigé (pour toi seulement) : Mailles : E = uR + uC ; Ohm : uR = R·i ; i = C·duC/dt. Donc RC·duC/dt + uC = E, soit duC/dt + uC/(RC) = E/(RC) : τ = RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi des mailles.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm et i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__000`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou substitution dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q2__001`
Question Q2 (0,5 pt) : Déterminer la constante A de la solution uC(t) = A·(1 − e^(−t/τ)).
Corrigé (pour toi seulement) : Quand t → ∞, uC → E (condensateur chargé), donc A = E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Donne A = E sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__000`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = E(1 − e^−1).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,63·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q3__001`
Question Q3 (0,5 pt) : Exprimer uC(τ) en fonction de E.
Corrigé (pour toi seulement) : uC(τ) = E(1 − e^−1) ≈ 0,63·E.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = E(1 − e^−1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,63·E.
    → à la place, l'élève commet cette erreur : 0,37·E.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__000`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
    → à la place, l'élève commet cette erreur : Utilise 0,37×E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q4__001`
Question Q4 (0,75 pt) : Déterminer τ avec la figure 3 et le résultat de Q3, en explicitant la démarche.
Corrigé (pour toi seulement) : 0,63×4,9 ≈ 3,1 V ; la droite horizontale uC = 3,1 V coupe la courbe à t ≈ 70 µs : τ ≈ 70 µs.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) ≈ 3,1 V.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : abscisse du point d'ordonnée 3,1 V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 70 µs.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__000`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 70 nF (conversions µs et kΩ).
    → à la place, l'élève commet cette erreur : Oublie la conversion kΩ → Ω.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q5__001`
Question Q5 (0,5 pt) : En déduire une valeur expérimentale de C.
Corrigé (pour toi seulement) : C = τ/R = 70×10^−6/1,00×10^3 = 7,0×10^−8 F = 70 nF.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 70 nF (conversions µs et kΩ).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q6__001`
Question Q6 (0,75 pt) : Déterminer l'épaisseur efilm déduite de C = 69,8 nF.
Corrigé (pour toi seulement) : efilm = ε0·εr·S/C = 8,85×10^−12×2,3×(0,21×0,28)/69,8×10^−9 ≈ 1,7×10^−5 m = 17 µm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e = ε0·εr·S/C.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S en m² (0,21×0,28) et C en F.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 17 µm.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__000`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 9.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil 2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q7__001`
Question Q7 (0,75 pt) : Discuter l'accord de ce résultat avec l'épaisseur de référence (u = 1,0 µm).
Corrigé (pour toi seulement) : z = |17 − 7,6|/1,0 ≈ 9,4 > 2 : désaccord net.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 9.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Désaccord.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__000`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,film·S/efilm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas efilm = 0.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,air·S/eair.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q8__001`
Question Q8 (1 pt) : En envisageant deux cas limites, vérifier la compatibilité de C' avec l'expression de C.
Corrigé (pour toi seulement) : eair = 0 : C' = ε0·εr,film·S/efilm (condensateur à film seul). efilm = 0 : C' = ε0·εr,air·S/eair (condensateur à air seul). On retrouve dans les deux cas C = ε0·εr·S/e.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cas eair = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C' = ε0·εr,film·S/efilm.
    → à la place, l'élève commet cette erreur : Simplification algébrique fausse.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cas efilm = 0.
    → à la place, l'élève commet cette erreur : Ne traite qu'un seul cas limite.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C' = ε0·εr,air·S/eair.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__000`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement de eair.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ε0·S/C' ≈ 7,5×10^−6 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : eair ≈ 4,2 µm.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `mesure-de-l-epaisseur-d-un-film-alimentaire__Q9__001`
Question Q9 (1 pt) : Déterminer eair en prenant efilm = 7,6 µm. Commenter.
Corrigé (pour toi seulement) : eair = εr,air·(ε0·S/C' − efilm/εr,film) = 1,0×(8,85×10^−12×0,0588/69,8×10^−9 − 7,6×10^−6/2,3) ≈ 4,2×10^−6 m = 4,2 µm : plus faible que l'épaisseur du film, mais pas négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement de eair.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ε0·S/C' ≈ 7,5×10^−6 m.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : eair ≈ 4,2 µm.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (non négligeable).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

---
## Exercice : Mostiglass, le vitrage moustiquaire rafraîchissant
Contexte et données : Vitrage perforé de fentes. Partie 1, diffraction par une fente de largeur ℓ : D = 3,00 m (u(D) = 0,01 m), λ = 650 nm, largeur de la tache centrale d = 6,0 mm (u(d) = 0,5 mm) ; θ = demi-angle de la tache centrale. Compatibilité : quotient |x − xref|/u(x) ; u(ℓ) = ℓ·√((u(d)/d)² + (u(D)/D)²) ; valeur de référence ℓ = 0,55 mm. Partie 2, effet Venturi : tunnel d'air chaud. Figure 5a (sans Mostiglass) : en régime permanent, T1 ≈ T2. Figure 5b (avec Mostiglass) : T1 ≈ 32 °C, T2 ≈ 27 °C. Données : v1 = 2,0 m/s ; ρair = 1,2 kg/m³ ; section du tunnel S0 = 4,0×10^−2 m² ; SA = 1,8×10^−3 m² (entrée des fentes) ; SB = 0,95×10^−3 m² (sortie) ; Dv = v·S ; Bernoulli horizontal : ½ρvA² + pA = ½ρvB² + pB ; T(K) = T(°C) + 273 ; ΔT/T = Δp/p avec T = température d'entrée en K et pA = 1,01×10^5 Pa.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q1__001`
Question Q1 (0,5 pt) : Donner une condition nécessaire à l'observation de la diffraction d'une onde lumineuse.
Corrigé (pour toi seulement) : L'ouverture (ou l'obstacle) doit avoir une dimension du même ordre de grandeur que la longueur d'onde, ou inférieure à environ 100 λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dimension de l'ouverture comparable à λ (ou inférieure à environ 100 λ).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__000`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ en radians (ou les unités de λ et ℓ précisées).
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__001`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ en radians (ou les unités de λ et ℓ précisées).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__000`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tan θ = (d/2)/D dans le triangle rectangle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ ≈ d/(2D).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__001`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__000`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (0,33 mm).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (nm, mm) et unité du résultat.
    → à la place, l'élève commet cette erreur : Oublie de convertir d en m.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__001`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ℓ ≈ 6,5×10^−4 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (nm, mm) et unité du résultat.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__000`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__000`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__001`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La Mostiglass rafraîchit l'air : intérêt confirmé.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__000`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Section constante S0, donc v1 = v2.
