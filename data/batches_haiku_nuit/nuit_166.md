# Lot 166 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_166.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Un parfum de rose
Contexte et données : Géraniol G (alcool, groupe hydroxyle entouré sur la représentation) et éthanoate de géranyle EG (ester). Table IR : O–H alcool 3 200–3 700 cm^−1 (forte) ; O–H acide 2 500–3 200 (très large) ; C–H 2 800–3 300 ; C=O 1 700–1 800 (forte, fine). Figure 1 : spectre avec une bande forte et fine vers 1 740 cm^−1 et aucune bande large entre 3 200 et 3 700 cm^−1. MG = 154,25 g/mol ; MEG = 196,29 g/mol ; densités : solution d'acide ≈ 1,0 ; géraniol 0,89 ; EG 0,92. Mécanisme en 5 étapes : H+ consommé à l'étape 1 et régénéré à l'étape 5 ; l'étape 4 libère une espèce A. Protocole : VA = 50 mL d'acide éthanoïque à CA = 1,0 mol/L + mG = 7,7 g de géraniol, deux gouttes d'acide sulfurique, chauffage à 55 °C pendant 2 h, puis séparation des phases dans une ampoule à décanter. Titrage de l'acide restant dans la phase aqueuse par la soude CB = 1,0 mol/L : VE = 32,8 mL (méthode des tangentes). Parfum : dose sans risque < 17,75 mg de géraniol par kg ; 0,001 % en masse de géraniol ; 0,15 mL par pulvérisation ; densité du parfum 0,84 ; personne de 65 kg.

### Fiche `un-parfum-de-rose__Q10__014`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 34 % (acide consommé / n max).
    → à la place, l'élève commet cette erreur : Calcule 3,3/5,0 = 66 % (utilise l'acide restant).

### Fiche `un-parfum-de-rose__Q10__015`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 34 % (acide consommé / n max).

### Fiche `un-parfum-de-rose__Q10__016`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 34 % (acide consommé / n max).

### Fiche `un-parfum-de-rose__Q10__017`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 34 % (acide consommé / n max).
    → à la place, l'élève commet cette erreur : Calcule 3,3/5,0 = 66 % (utilise l'acide restant).

### Fiche `un-parfum-de-rose__Q11__002`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 9×10^5 et commentaire.

### Fiche `un-parfum-de-rose__Q11__003`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `un-parfum-de-rose__Q11__004`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dose maximale ≈ 1,15 g.
    → à la place, l'élève commet cette erreur : Mélange mg et g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
    → à la place, l'élève commet cette erreur : Utilise 0,001 au lieu de 0,001 % (facteur 100).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `un-parfum-de-rose__Q11__005`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `un-parfum-de-rose__Q11__006`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `un-parfum-de-rose__Q11__007`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `un-parfum-de-rose__Q11__008`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
    → à la place, l'élève commet cette erreur : Utilise 0,001 au lieu de 0,001 % (facteur 100).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `un-parfum-de-rose__Q11__009`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 9×10^5 et commentaire.

### Fiche `un-parfum-de-rose__Q11__010`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
    → à la place, l'élève commet cette erreur : Utilise 0,001 au lieu de 0,001 % (facteur 100).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `un-parfum-de-rose__Q11__011`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dose maximale ≈ 1,15 g.
    → à la place, l'élève commet cette erreur : Mélange mg et g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `un-parfum-de-rose__Q11__012`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 9×10^5 et commentaire.

### Fiche `un-parfum-de-rose__Q11__013`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 9×10^5 et commentaire.

### Fiche `un-parfum-de-rose__Q11__014`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 9×10^5 et commentaire.

### Fiche `un-parfum-de-rose__Q11__015`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 9×10^5 et commentaire.

### Fiche `un-parfum-de-rose__Q11__016`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.

### Fiche `un-parfum-de-rose__Q11__017`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dose maximale ≈ 1,15 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
    → à la place, l'élève commet cette erreur : Utilise 0,001 au lieu de 0,001 % (facteur 100).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 9×10^5 et commentaire.

### Fiche `un-parfum-de-rose__Q1__002`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__003`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle, famille des alcools.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__004`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__005`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle : ester.
    → à la place, l'élève commet cette erreur : Classe l'EG dans les cétones.

### Fiche `un-parfum-de-rose__Q1__006`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__007`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle : ester.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `un-parfum-de-rose__Q1__008`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle, famille des alcools.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__009`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle, famille des alcools.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__010`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__011`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle : ester.
    → à la place, l'élève commet cette erreur : Classe l'EG dans les cétones.

### Fiche `un-parfum-de-rose__Q1__012`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__013`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__014`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle : ester.
    → à la place, l'élève commet cette erreur : Classe l'EG dans les cétones.

### Fiche `un-parfum-de-rose__Q1__015`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__016`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle, famille des alcools.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__017`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe hydroxyle, famille des alcools.
    → à la place, l'élève commet cette erreur : Nomme le groupe « carboxyle ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle : ester.
    → à la place, l'élève commet cette erreur : Classe l'EG dans les cétones.

### Fiche `un-parfum-de-rose__Q2__002`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
    → à la place, l'élève commet cette erreur : Ne justifie que par une seule bande, sans parler de l'absence de O–H.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `un-parfum-de-rose__Q2__003`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__004`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__005`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `un-parfum-de-rose__Q2__006`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__007`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle.
    → à la place, l'élève commet cette erreur : Attribue le spectre au géraniol.

### Fiche `un-parfum-de-rose__Q2__008`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__009`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
    → à la place, l'élève commet cette erreur : Ne justifie que par une seule bande, sans parler de l'absence de O–H.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanoate de géranyle.
    → à la place, l'élève commet cette erreur : Attribue le spectre au géraniol.

### Fiche `un-parfum-de-rose__Q2__010`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__011`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__012`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
    → à la place, l'élève commet cette erreur : Ne justifie que par une seule bande, sans parler de l'absence de O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__013`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__014`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
    → à la place, l'élève commet cette erreur : Ne justifie que par une seule bande, sans parler de l'absence de O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__015`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.
