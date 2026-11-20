# Lot 131 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_131.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Ne jamais mélanger eau de Javel et acide
Contexte et données : Eau de Javel : pH entre 11,5 et 12,5 ; couple HClO/ClO−, pKA = 7,5 ; C0(ClO−) = 0,40 mol/L. Mélange de 1 L d'eau de Javel et de 1 L d'acide chlorhydrique : solution Sm de pH ≈ 0. Couples HClO/Cl2 (HClO oxydant) et Cl2/Cl− (Cl− réducteur). Réaction : Cl− + HClO + H3O+ ⇄ Cl2(g) + 2H2O, supposée totale, HClO limitant (0,40 mol). Vm(Cl2) = 24 L/mol à 20 °C sous 1 atm. Acide chlorhydrique commercial : M(HCl) = 36,5 g/mol, w = 23 %, ρ = 1 120,0 g/L. Titrage : solution S = acide commercial dilué 500 fois (1,0 L) ; VS = 20,0 mL titrés par la soude Cb = 2,0×10^−2 mol/L ; document 2 : maximum de dpH/dVb à Véq = 14,0 mL. Dégradation de l'eau de Javel : 2ClO− + 2H2O → 2Cl− + O2 + 2H2O ; « à conserver au frais ». Document 3 : C(ClO−) décroît depuis 0,40 mol/L ; à 30 °C, C = 0,20 mol/L au bout d'environ 100 jours ; la décroissance est plus rapide à 35 °C et plus lente à 20 °C ; à 20 °C, après 540 jours, C ≈ 0,05 mol/L. La bouteille de l'étudiant était ouverte depuis 18 mois à 20 °C.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__008`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Basse température : dégradation ralentie.
    → à la place, l'élève commet cette erreur : Invoque l'évaporation du produit.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__009`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__010`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__011`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Basse température : dégradation ralentie.
    → à la place, l'élève commet cette erreur : Invoque l'évaporation du produit.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__012`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__013`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__014`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__015`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__016`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q15__017`
Question Q15 (0,25 pt) : Justifier la recommandation « à conserver au frais ».
Corrigé (pour toi seulement) : À basse température, la dégradation des ions ClO− est ralentie : l'eau de Javel se conserve plus longtemps.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Basse température : dégradation ralentie.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__002`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moins de ClO−, donc moins de Cl2 formé.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__003`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
    → à la place, l'élève commet cette erreur : Utilise la courbe à 35 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__004`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moins de ClO−, donc moins de Cl2 formé.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__005`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
    → à la place, l'élève commet cette erreur : Utilise la courbe à 35 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__006`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Pas de lien avec la quantité de Cl2.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__007`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__008`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moins de ClO−, donc moins de Cl2 formé.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__009`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Pas de lien avec la quantité de Cl2.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__010`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moins de ClO−, donc moins de Cl2 formé.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__011`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
    → à la place, l'élève commet cette erreur : Utilise la courbe à 35 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Pas de lien avec la quantité de Cl2.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__012`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moins de ClO−, donc moins de Cl2 formé.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__013`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moins de ClO−, donc moins de Cl2 formé.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__014`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moins de ClO−, donc moins de Cl2 formé.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__015`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__016`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moins de ClO−, donc moins de Cl2 formé.
    → à la place, l'élève commet cette erreur : Pas de lien avec la quantité de Cl2.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q16__017`
Question Q16 (0,5 pt) : Justifier que la bouteille ouverte depuis 18 mois à 20 °C explique la faible quantité de gaz produite.
Corrigé (pour toi seulement) : 18 mois ≈ 540 jours : à 20 °C, C ≈ 0,05 mol/L, soit environ 8 fois moins que 0,40 mol/L ; moins de ClO−, donc moins de HClO, donc moins de Cl2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 0,05 mol/L après environ 540 jours à 20 °C.
    → à la place, l'élève commet cette erreur : Utilise la courbe à 35 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moins de ClO−, donc moins de Cl2 formé.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__002`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Inverse acide et base.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__003`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__004`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontière à pH = pKA = 7,5.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Inverse acide et base.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__005`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO à gauche, ClO− à droite.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__006`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO à gauche, ClO− à droite.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__007`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__008`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO à gauche, ClO− à droite.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__009`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontière à pH = pKA = 7,5.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Inverse acide et base.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__010`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Inverse acide et base.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__011`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO à gauche, ClO− à droite.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__012`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__013`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__014`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontière à pH = pKA = 7,5.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO à gauche, ClO− à droite.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__015`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Inverse acide et base.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__016`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontière à pH = pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q1__017`
Question Q1 (0,5 pt) : Représenter le diagramme de prédominance du couple HClO/ClO−.
Corrigé (pour toi seulement) : pH < 7,5 : HClO prédomine ; pH > 7,5 : ClO− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontière à pH = pKA = 7,5.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO à gauche, ClO− à droite.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__002`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__003`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__004`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__005`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__006`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__007`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ClO− prédomine.
    → à la place, l'élève commet cette erreur : Répond HClO.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__008`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ClO− prédomine.
    → à la place, l'élève commet cette erreur : Répond HClO.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__009`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.
