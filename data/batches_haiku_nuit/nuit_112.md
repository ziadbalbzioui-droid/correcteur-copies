# Lot 112 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_112.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le Schweppes : un bon antipaludique ?
Contexte et données : Traitement du paludisme : 3 prises par jour de 8 mg de quinine par kg de masse corporelle, pendant 7 jours. Quinine : M = 324 g/mol ; la molécule contient un groupe hydroxyle OH ; dibase Q de pKA 4,4 et 9,0 (formes QH2^2+, QH+, Q). Le spectre d'émission de fluorescence d'une solution acidifiée de quinine est maximal vers 450 nm. Sous UV : QH2^2+ fluorescence bleue, QH+ violette, Q non fluorescente. If = K·I0·C. Étalonnage : solution mère S0 à C0 = 1,30×10^−5 mol/L ; étalons de Vf = 10,0 mL : S1 5,20×10^−6 → 728 ; S2 3,25×10^−6 → 480 ; S3 1,68×10^−6 → 253 ; S4 1,30×10^−6 → 219 ; S5 0,65×10^−6 → 116 (If en u.a.). La courbe If = f(C) est une droite passant par l'origine. Schweppes dilué 100 fois : If = 319 u.a., ce qui se lit C ≈ 2,2×10^−6 mol/L. Limite pour les boissons tonic : 100 mg/L. Partie B : 20,0 mL de Schweppes dégazé titrés par la soude CB = 0,100 mol/L ; AH3 + 3HO− → A^3− + 3H2O ; VBéq = 13,2 mL (maximum de la dérivée), pHéq ≈ 8,3. Couples CO2,H2O/HCO3− et HCO3−/CO3^2−. Concentration maximale admissible en acide citrique : 7,8×10^−2 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__002`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K et I0 constants : proportionnalité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__003`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Invoque la loi de Beer-Lambert sans lien avec la relation donnée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__004`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__005`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__006`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K et I0 constants : proportionnalité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__007`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K et I0 constants : proportionnalité.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite qui ne passe pas par l'origine (affine).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__008`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__009`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K et I0 constants : proportionnalité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__010`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Invoque la loi de Beer-Lambert sans lien avec la relation donnée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite qui ne passe pas par l'origine (affine).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__011`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__012`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Invoque la loi de Beer-Lambert sans lien avec la relation donnée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__013`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K et I0 constants : proportionnalité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__014`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite qui ne passe pas par l'origine (affine).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__015`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K et I0 constants : proportionnalité.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Droite passant par l'origine.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__016`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K et I0 constants : proportionnalité.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : Parle d'une droite qui ne passe pas par l'origine (affine).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q6__017`
Question Q6 (0,5 pt) : Justifier l'allure de la courbe If = f(Cf).
Corrigé (pour toi seulement) : If = K·I0·C avec K et I0 constants : If est proportionnelle à C, d'où une droite passant par l'origine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K et I0 constants : proportionnalité.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Droite passant par l'origine.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__002`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 100.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__003`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 100.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 2,2×10^−4 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__004`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 100.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__005`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture Cf ≈ 2,2×10^−6 mol/L.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 100.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 2,2×10^−4 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__006`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 100.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__007`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 100.
    → à la place, l'élève commet cette erreur : Divise par 100.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 2,2×10^−4 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__008`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 100.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 2,2×10^−4 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__009`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 100.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__010`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 100.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__011`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture Cf ≈ 2,2×10^−6 mol/L.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 100.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__012`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 100.
    → à la place, l'élève commet cette erreur : Oublie le facteur de dilution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__013`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 100.
    → à la place, l'élève commet cette erreur : Oublie le facteur de dilution.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 2,2×10^−4 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__014`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 100.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 2,2×10^−4 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__015`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture Cf ≈ 2,2×10^−6 mol/L.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 100.
    → à la place, l'élève commet cette erreur : Divise par 100.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C ≈ 2,2×10^−4 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__016`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 100.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q7__017`
Question Q7 (0,75 pt) : Déterminer la concentration en quinine dans le Schweppes (dilué 100 fois : If = 319 u.a.).
Corrigé (pour toi seulement) : Lecture : If = 319 ↔ Cf ≈ 2,2×10^−6 mol/L ; facteur de dilution 100 : C ≈ 2,2×10^−4 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture Cf ≈ 2,2×10^−6 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 100.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C ≈ 2,2×10^−4 mol/L.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__002`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
    → à la place, l'élève commet cette erreur : Divise par M au lieu de multiplier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inférieur à 100 mg/L : respecté.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__003`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__004`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__005`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__006`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
    → à la place, l'élève commet cette erreur : Compare des g/L à des mg/L sans conversion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inférieur à 100 mg/L : respecté.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__007`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__008`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__009`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
    → à la place, l'élève commet cette erreur : Divise par M au lieu de multiplier.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__010`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__011`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__012`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__013`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
    → à la place, l'élève commet cette erreur : Compare des g/L à des mg/L sans conversion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__014`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inférieur à 100 mg/L : respecté.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__015`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__016`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q8__017`
Question Q8 (0,5 pt) : Indiquer si le Schweppes respecte le critère de 100 mg/L.
Corrigé (pour toi seulement) : Cm = C·M = 2,2×10^−4×324 ≈ 7,1×10^−2 g/L = 71 mg/L < 100 mg/L : critère respecté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 71 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inférieur à 100 mg/L : respecté.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q9__002`
Question Q9 (1 pt) : Expliquer si une personne de 50 kg peut utiliser le Schweppes pour traiter le paludisme. (Résolution de problème.)
Corrigé (pour toi seulement) : Une prise = 8×50 = 400 mg de quinine. Volume nécessaire = 400/71 ≈ 5,6 L par prise, trois fois par jour : irréaliste, le Schweppes ne permet pas de traiter le paludisme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse par prise : 400 mg.
    → à la place, l'élève commet cette erreur : Oublie la masse corporelle (8 mg seulement).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = m/Cm.
    → à la place, l'élève commet cette erreur : V = Cm/m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 5,6 L par prise.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Irréaliste (3 prises par jour) : non.
    → à la place, l'élève commet cette erreur : Conclut que c'est possible.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q9__003`
Question Q9 (1 pt) : Expliquer si une personne de 50 kg peut utiliser le Schweppes pour traiter le paludisme. (Résolution de problème.)
Corrigé (pour toi seulement) : Une prise = 8×50 = 400 mg de quinine. Volume nécessaire = 400/71 ≈ 5,6 L par prise, trois fois par jour : irréaliste, le Schweppes ne permet pas de traiter le paludisme.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse par prise : 400 mg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = m/Cm.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 5,6 L par prise.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Irréaliste (3 prises par jour) : non.
