# Lot 111 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_111.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__016`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum vers 450 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lumière bleue.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q2__017`
Question Q2 (0,5 pt) : Justifier, à l'aide du spectre d'émission, la couleur de la fluorescence d'une solution acidifiée de quinine.
Corrigé (pour toi seulement) : Maximum d'émission vers 450 nm, ce qui correspond au bleu (violet-bleu).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Maximum vers 450 nm.
    → à la place, l'élève commet cette erreur : Ne lit pas le spectre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lumière bleue.
    → à la place, l'élève commet cette erreur : Annonce une lumière jaune (couleur complémentaire).

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__002`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières à 4,4 et 9,0.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
    → à la place, l'élève commet cette erreur : Ordre inversé (Q prédomine à pH acide).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleurs bleue / violette / aucune.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__003`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleurs bleue / violette / aucune.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__004`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleurs bleue / violette / aucune.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__005`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières à 4,4 et 9,0.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleurs bleue / violette / aucune.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__006`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleurs bleue / violette / aucune.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__007`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleurs bleue / violette / aucune.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__008`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleurs bleue / violette / aucune.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__009`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières à 4,4 et 9,0.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleurs bleue / violette / aucune.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__010`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleurs bleue / violette / aucune.
    → à la place, l'élève commet cette erreur : Attribue le violet à QH2^2+.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__011`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleurs bleue / violette / aucune.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__012`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières à 4,4 et 9,0.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleurs bleue / violette / aucune.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__013`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières à 4,4 et 9,0.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
    → à la place, l'élève commet cette erreur : Ordre inversé (Q prédomine à pH acide).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleurs bleue / violette / aucune.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__014`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleurs bleue / violette / aucune.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__015`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleurs bleue / violette / aucune.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__016`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 4,4 et 9,0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleurs bleue / violette / aucune.
    → à la place, l'élève commet cette erreur : Attribue le violet à QH2^2+.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q3__017`
Question Q3 (0,75 pt) : Décrire le diagramme de prédominance des formes de la quinine et en déduire les couleurs de fluorescence selon le pH.
Corrigé (pour toi seulement) : pH < 4,4 : QH2^2+ prédomine (fluorescence bleue) ; 4,4 < pH < 9,0 : QH+ (violette) ; pH > 9,0 : Q (pas de fluorescence).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières à 4,4 et 9,0.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre QH2^2+ / QH+ / Q quand le pH augmente.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleurs bleue / violette / aucune.
    → à la place, l'élève commet cette erreur : Attribue le violet à QH2^2+.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__002`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : C0·V0 = C4·V4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__003`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : C0·V0 = C4·V4.
    → à la place, l'élève commet cette erreur : V0 = C0·V4/C4 (100 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 1,00 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__004`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : C0·V0 = C4·V4.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__005`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : C0·V0 = C4·V4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__006`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : C0·V0 = C4·V4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__007`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : C0·V0 = C4·V4.
    → à la place, l'élève commet cette erreur : V0 = C0·V4/C4 (100 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__008`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : C0·V0 = C4·V4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__009`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : C0·V0 = C4·V4.
    → à la place, l'élève commet cette erreur : V0 = C0·V4/C4 (100 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__010`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : C0·V0 = C4·V4.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 1,00 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__011`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : C0·V0 = C4·V4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__012`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : C0·V0 = C4·V4.
    → à la place, l'élève commet cette erreur : V0 = C0·V4/C4 (100 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__013`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : C0·V0 = C4·V4.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 1,00 mL.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__014`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : C0·V0 = C4·V4.
    → à la place, l'élève commet cette erreur : V0 = C0·V4/C4 (100 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 1,00 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__015`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : C0·V0 = C4·V4.
    → à la place, l'élève commet cette erreur : V0 = C0·V4/C4 (100 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 1,00 mL.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__016`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : C0·V0 = C4·V4.
    → à la place, l'élève commet cette erreur : V0 = C0·V4/C4 (100 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 1,00 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q4__017`
Question Q4 (0,5 pt) : Calculer le volume de solution mère S0 à prélever pour préparer S4.
Corrigé (pour toi seulement) : C0·V0 = C4·V4 ⇒ V0 = 1,30×10^−6×10,0/1,30×10^−5 = 1,00 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : C0·V0 = C4·V4.
    → à la place, l'élève commet cette erreur : V0 = C0·V4/C4 (100 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 1,00 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__002`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 1,00 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__003`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 1,00 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 10,0 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__004`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 1,00 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 10,0 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Remplit la fiole d'eau d'abord puis ajoute la solution mère.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__005`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Remplit la fiole d'eau d'abord puis ajoute la solution mère.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__006`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 1,00 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Remplit la fiole d'eau d'abord puis ajoute la solution mère.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__007`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__008`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 10,0 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__009`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__010`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Remplit la fiole d'eau d'abord puis ajoute la solution mère.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__011`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__012`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 10,0 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__013`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
    → à la place, l'élève commet cette erreur : Remplit la fiole d'eau d'abord puis ajoute la solution mère.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__014`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 1,00 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 10,0 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__015`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 1,00 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 10,0 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__016`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 1,00 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 10,0 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `le-schweppes-un-bon-antipaludique-sans-risque-pour-la-sante__Q5__017`
Question Q5 (0,75 pt) : Indiquer le protocole pour préparer S4, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 1,00 mL de S0 avec une pipette jaugée de 1,00 mL, l'introduire dans une fiole jaugée de 10,0 mL, ajouter de l'eau distillée, agiter, compléter jusqu'au trait de jauge, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 1,00 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 10,0 mL.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge et homogénéiser.
