# Lot 054 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_054.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : L'acide azélaïque dans les cosmétiques
Contexte et données : Acide azélaïque HOOC–(CH2)7–COOH : diacide faible AH2, pKa1 = 4,55, pKa2 = 5,50. Nomenclature : nonane = 9 carbones ; acide carboxylique « acide …oïque » ; préfixe di pour 2 groupes identiques. pH de la peau ≈ 4,7. Sérum annoncé à 10 % en masse : flacon de 30,0 mL dilué dans une fiole de 100,0 mL ; Va = 10,0 mL de solution diluée titrés par la soude Cb = 0,200 mol/L ; AH2 + 2HO− → A^2− + 2H2O ; VE = 17,3 mL (méthode des tangentes). dsérum = 1,03 ; ρeau = 1,00 g/mL ; M = 188,2 g/mol ; u(w) = 0,4 %.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__014`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 10 % en tenant compte de u(w) : cohérent.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__015`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse du sérum ≈ 30,9 g (densité).
    → à la place, l'élève commet cette erreur : Divise par 30,0 mL (oublie la densité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 10,5 %.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Conclut non conforme car 10,5 ≠ 10.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__016`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 10,5 %.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 10 % en tenant compte de u(w) : cohérent.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__017`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Conclut non conforme car 10,5 ≠ 10.

---
## Exercice : L'ammoniac, un futur carburant pour les transports maritimes
Contexte et données : NH3 : Z(N) = 7 ; électronégativités χ(N) = 3,04, χ(H) = 2,20, χ(O) = 3,44 ; molécule pyramidale. pKA(NH4+/NH3) = 9,2. Indicateurs : hélianthine 3,1–4,4 ; rouge de méthyle 4,2–6,2 ; BBT 6,0–7,6 (jaune/bleu) ; thymolphtaléine 9,3–10,5. Expérience du jet d'eau, puis ajout de BBT ; solution d'ammoniac de pH 11,0. Titrage simulé de VB = 20,0 mL par HCl CA = 0,100 mol/L : méthode des tangentes, Véq = 10,0 mL et pHéq ≈ 5,5. Synthèse : 6,0 mol de N2 + 6,0 mol de H2 donnent 0,80 mol de NH3. Projet de Pilbara : 640 t de H2 par an ; rendement de production d'ammoniac de 20 %. Électrodes : 2H+ + 2e− → H2 ; 2H2O → O2 + 4H+ + 4e−. L'électrode A est reliée à la borne négative, l'électrode B à la borne positive ; 4,0 mL de gaz recueillis côté A et 2,0 mL côté B. Vm = 24 L/mol ; NA = 6,02×10^23 ; e = 1,6×10^−19 C ; Q = I·Δt = ne·NA·e ; durée 3 min 20 s ; I = 0,16 A ; M(H) = 1,0 ; M(N) = 14,0 g/mol.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__002`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : N2 + H2 → NH3 non équilibrée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__003`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__004`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : N2 + H2 → NH3 non équilibrée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__005`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : N2 + H2 → NH3 non équilibrée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__006`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N2 + 3H2 → 2NH3.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__007`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : N2 + H2 → NH3 non équilibrée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__008`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : N2 + H2 → NH3 non équilibrée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__009`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N2 + 3H2 → 2NH3.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__010`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N2 + 3H2 → 2NH3.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__011`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : N2 + H2 → NH3 non équilibrée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__012`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N2 + 3H2 → 2NH3.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__013`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N2 + 3H2 → 2NH3.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__014`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N2 + 3H2 → 2NH3.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__015`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : N2 + H2 → NH3 non équilibrée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__016`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N2 + 3H2 → 2NH3.
    → à la place, l'élève commet cette erreur : N2 + H2 → NH3 non équilibrée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q10__017`
Question Q10 (0,25 pt) : Écrire l'équation de synthèse de l'ammoniac.
Corrigé (pour toi seulement) : N2 + 3H2 → 2NH3.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N2 + 3H2 → 2NH3.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__002`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__003`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xmax = 2,0 mol (H2 limitant).
    → à la place, l'élève commet cette erreur : xmax = 6,0 mol (N2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__004`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__005`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__006`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf = 0,40 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xmax = 2,0 mol (H2 limitant).
    → à la place, l'élève commet cette erreur : xmax = 6,0 mol (N2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__007`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__008`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf < xmax : non totale.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__009`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__010`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__011`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf = 0,40 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xmax = 2,0 mol (H2 limitant).
    → à la place, l'élève commet cette erreur : xmax = 6,0 mol (N2 limitant).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf < xmax : non totale.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__012`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__013`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__014`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf = 0,40 mol.
    → à la place, l'élève commet cette erreur : xf = 0,80 mol.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xmax = 2,0 mol (H2 limitant).
    → à la place, l'élève commet cette erreur : xmax = 6,0 mol (N2 limitant).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf < xmax : non totale.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__015`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf = 0,40 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf < xmax : non totale.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__016`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf = 0,40 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xmax = 2,0 mol (H2 limitant).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q11__017`
Question Q11 (0,75 pt) : Déterminer l'avancement final xf, le comparer à xmax et conclure.
Corrigé (pour toi seulement) : 2xf = 0,80 ⇒ xf = 0,40 mol. xmax : N2 → 6,0 mol ; H2 → 6,0/3 = 2,0 mol ; xmax = 2,0 mol (H2 limitant). xf < xmax : réaction non totale (τ = 20 %).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xf = 0,40 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : xmax = 2,0 mol (H2 limitant).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : xf < xmax : non totale.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__002`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__003`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A : H2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__004`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__005`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A : H2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__006`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
    → à la place, l'élève commet cette erreur : Inverse les gaz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__007`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
    → à la place, l'élève commet cette erreur : Inverse les gaz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__008`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A : H2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__009`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__010`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
    → à la place, l'élève commet cette erreur : Inverse les gaz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__011`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A : H2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__012`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
    → à la place, l'élève commet cette erreur : Inverse les gaz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__013`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__014`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A : H2.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `l-ammoniac-un-futur-carburant-pour-les-transports__Q13__015`
Question Q13 (0,75 pt) : Associer à chaque électrode (A, B) une équation électrochimique et nommer les gaz formés.
Corrigé (pour toi seulement) : A (borne −, réduction) : 2H+ + 2e− → H2, dihydrogène. B (borne +, oxydation) : 2H2O → O2 + 4H+ + 4e−, dioxygène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Borne − : apport d'électrons, réduction.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A : H2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B : O2.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
