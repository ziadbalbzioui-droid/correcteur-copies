# Lot 042 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_042.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Étude d'un vernis à ongles
Contexte et données : Synthèse de l'éthanoate d'éthyle CH3COOC2H5 (acide éthanoïque + éthanol, acide sulfurique, chauffage à reflux). Étape 1 du mécanisme : flèche courbe d'un doublet non liant d'un oxygène vers H+. Protocole : V1 = 11,7 mL d'éthanol, V2 = 14,3 mL d'acide éthanoïque, 5 gouttes d'acide sulfurique, reflux 15 min (étape 1) ; ampoule à décanter avec 50 mL d'eau salée, élimination de la phase aqueuse (étape 2) ; lavage par l'hydrogénocarbonate de sodium, séchage, filtration (étape 3). Données (M en g/mol ; ρ en g/mL ; solubilité dans l'eau salée) : acide éthanoïque 60,0 ; 1,05 ; très grande — éthanol 46,1 ; 0,789 ; très grande — éthanoate d'éthyle 88,1 ; 0,902 ; presque nulle — acide sulfurique 98,0 ; très grande — eau salée ρ = 1,15. Couples CO2,H2O/HCO3− et CH3COOH/CH3COO−. Volume d'ester obtenu : 12,0 mL ; acide éthanoïque en excès. Propositions : A, éthanol en excès ; B, doubler l'acide sulfurique ; C, éliminer l'eau formée. Dosage du pigment Fe2O3 (optimum à 5 % en masse) : solution mère C0 = 3,58×10^−4 mol/L d'ions Fe2+ ; étalons de 50,0 mL avec Vi = 2,0 à 12,0 mL (S5 : 10,0 mL). Spectre d'absorption : maximum vers 510 nm. Courbe d'étalonnage A = f(C) : droite passant par l'origine ; A = 0,360 correspond à C = 32 µmol/L. Échantillon : m = 0,0103 g de vernis dans 50,0 mL ; Fe2O3 + 6H3O+ → 2Fe3+ + 9H2O ; chaque Fe3+ devient un Fe2+ ; As = 0,360 ; M(Fe2O3) = 159,7 g/mol.

### Fiche `etude-d-un-vernis-a-ongles__Q3__006`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absent de l'équation-bilan.

### Fiche `etude-d-un-vernis-a-ongles__Q3__007`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absent de l'équation-bilan.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-un-vernis-a-ongles__Q3__008`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absent de l'équation-bilan.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q3__009`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (accélère, régénéré).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absent de l'équation-bilan.

### Fiche `etude-d-un-vernis-a-ongles__Q3__010`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absent de l'équation-bilan.

### Fiche `etude-d-un-vernis-a-ongles__Q3__011`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (accélère, régénéré).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absent de l'équation-bilan.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q3__012`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (accélère, régénéré).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absent de l'équation-bilan.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `etude-d-un-vernis-a-ongles__Q3__013`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (accélère, régénéré).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absent de l'équation-bilan.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q3__014`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absent de l'équation-bilan.

### Fiche `etude-d-un-vernis-a-ongles__Q3__015`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absent de l'équation-bilan.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-un-vernis-a-ongles__Q3__016`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition (accélère, régénéré).
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absent de l'équation-bilan.

### Fiche `etude-d-un-vernis-a-ongles__Q3__017`
Question Q3 (0,5 pt) : Définir un catalyseur et justifier que l'acide sulfurique joue ce rôle.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction et est régénérée ; l'acide sulfurique n'apparaît pas dans l'équation de la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition (accélère, régénéré).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absent de l'équation-bilan.

### Fiche `etude-d-un-vernis-a-ongles__Q4__002`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étape 2.
    → à la place, l'élève commet cette erreur : Répond étape 3 (lavage et purification).

### Fiche `etude-d-un-vernis-a-ongles__Q4__003`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q4__004`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q4__005`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étape 2.
    → à la place, l'élève commet cette erreur : Répond étape 3 (lavage et purification).

### Fiche `etude-d-un-vernis-a-ongles__Q4__006`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q4__007`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étape 2.
    → à la place, l'élève commet cette erreur : Répond étape 3 (lavage et purification).

### Fiche `etude-d-un-vernis-a-ongles__Q4__008`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q4__009`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étape 2.
    → à la place, l'élève commet cette erreur : Répond étape 3 (lavage et purification).

### Fiche `etude-d-un-vernis-a-ongles__Q4__010`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q4__011`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q4__012`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q4__013`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étape 2.
    → à la place, l'élève commet cette erreur : Répond étape 3 (lavage et purification).

### Fiche `etude-d-un-vernis-a-ongles__Q4__014`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étape 2.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `etude-d-un-vernis-a-ongles__Q4__015`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q4__016`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étape 2.

### Fiche `etude-d-un-vernis-a-ongles__Q4__017`
Question Q4 (0,25 pt) : Indiquer l'étape du protocole qui correspond à une extraction.
Corrigé (pour toi seulement) : L'étape 2 (ampoule à décanter avec de l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étape 2.
    → à la place, l'élève commet cette erreur : Répond étape 3 (lavage et purification).

### Fiche `etude-d-un-vernis-a-ongles__Q5__002`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des masses volumiques (0,902 < 1,15).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__003`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique (ester) en haut.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
    → à la place, l'élève commet cette erreur : Met l'éthanol dans la phase organique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transformation non totale : réactifs encore présents.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `etude-d-un-vernis-a-ongles__Q5__004`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
    → à la place, l'élève commet cette erreur : Met l'éthanol dans la phase organique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__005`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__006`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__007`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__008`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__009`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__010`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__011`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des masses volumiques (0,902 < 1,15).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique (ester) en haut.
    → à la place, l'élève commet cette erreur : Place l'ester en bas.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
    → à la place, l'élève commet cette erreur : Met l'éthanol dans la phase organique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__012`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__013`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des masses volumiques (0,902 < 1,15).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
    → à la place, l'élève commet cette erreur : Met l'éthanol dans la phase organique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transformation non totale : réactifs encore présents.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-un-vernis-a-ongles__Q5__014`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des masses volumiques (0,902 < 1,15).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique (ester) en haut.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transformation non totale : réactifs encore présents.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q5__015`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q5__016`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Phase organique (ester) en haut.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transformation non totale : réactifs encore présents.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `etude-d-un-vernis-a-ongles__Q5__017`
Question Q5 (1 pt) : Décrire l'ampoule à décanter après l'étape 2 : position et contenu des phases. Justifier.
Corrigé (pour toi seulement) : Phase supérieure : organique, éthanoate d'éthyle (presque insoluble dans l'eau salée, ρ = 0,902). Phase inférieure : aqueuse (eau salée, ρ ≈ 1,15) contenant l'acide éthanoïque, l'éthanol et l'acide sulfurique (très solubles dans l'eau salée).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des masses volumiques (0,902 < 1,15).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique (ester) en haut.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase aqueuse : acide, éthanol, acide sulfurique (solubilités).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transformation non totale : réactifs encore présents.

### Fiche `etude-d-un-vernis-a-ongles__Q6__002`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation acido-basique correcte.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q6__003`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation acido-basique correcte.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dioxyde de carbone.
    → à la place, l'élève commet cette erreur : Dihydrogène.

### Fiche `etude-d-un-vernis-a-ongles__Q6__004`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation acido-basique correcte.
    → à la place, l'élève commet cette erreur : Fait réagir HCO3− comme un acide.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q6__005`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation acido-basique correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dioxyde de carbone.
    → à la place, l'élève commet cette erreur : Dihydrogène.

### Fiche `etude-d-un-vernis-a-ongles__Q6__006`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation acido-basique correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q6__007`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation acido-basique correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.
