# Lot 001 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_001.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Acidité des sols
Contexte et données : Acide fulvique (groupes entourés : alcool, acide carboxylique, cétone). Couples H2CO3/HCO3− (pKA1) et HCO3−/CO3^2− (pKA2). Figure 2 (diagramme de distribution) : espèce 1 majoritaire à pH faible, espèce 2 au milieu, espèce 3 à pH élevé ; les courbes 1 et 2 se croisent à pH ≈ 6,4. Terre de bruyère : pH ≈ 5. Chaulage avec Ca(OH)2 : solution S, m = 0,250 g dans V = 200 mL ; Ke = 1,00×10^−14 ; M(Ca(OH)2) = 74,0 g/mol ; 1 ha = 1,00×10^4 m² ; 1 t = 1,00×10^3 kg. Figure 3 : pour 100 g de terre, il faut n = 2,5 mmol d'ions calcium pour atteindre pH = 6,50. Masse de sol à chauler (en tonnes) : mc = 1,4×S×e (S en m², e en m). Parcelle de 1,00 ha traitée sur 10,0 cm, pH visé 6,50.

### Fiche `acidite-des-sols__Q2__004`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q2__005`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : cède un proton H+.

### Fiche `acidite-des-sols__Q2__006`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : cède un proton H+.

### Fiche `acidite-des-sols__Q2__007`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide carboxylique.
    → à la place, l'élève commet cette erreur : Répond « alcool ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q2__008`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide carboxylique.
    → à la place, l'élève commet cette erreur : Répond « alcool ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q2__009`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : cède un proton H+.

### Fiche `acidite-des-sols__Q2__010`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : cède un proton H+.

### Fiche `acidite-des-sols__Q2__011`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q2__012`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `acidite-des-sols__Q2__013`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide carboxylique.
    → à la place, l'élève commet cette erreur : Répond « alcool ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q2__014`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q2__015`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `acidite-des-sols__Q2__016`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : cède un proton H+.

### Fiche `acidite-des-sols__Q2__017`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `acidite-des-sols__Q3__002`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 1 = H2CO3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__003`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 1 = H2CO3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `acidite-des-sols__Q3__004`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
    → à la place, l'élève commet cette erreur : Inverse les espèces 1 et 3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__005`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 2 = HCO3−.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__006`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 2 = HCO3−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__007`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 1 = H2CO3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__008`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 1 = H2CO3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__009`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 1 = H2CO3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `acidite-des-sols__Q3__010`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 1 = H2CO3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 2 = HCO3−.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `acidite-des-sols__Q3__011`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `acidite-des-sols__Q3__012`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 1 = H2CO3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 2 = HCO3−.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__013`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
    → à la place, l'élève commet cette erreur : Inverse les espèces 1 et 3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 2 = HCO3−.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__014`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
    → à la place, l'élève commet cette erreur : Inverse les espèces 1 et 3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `acidite-des-sols__Q3__015`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 2 = HCO3−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__016`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
    → à la place, l'élève commet cette erreur : Inverse les espèces 1 et 3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `acidite-des-sols__Q3__017`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 1 = H2CO3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce 2 = HCO3−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `acidite-des-sols__Q4__002`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Amphotère (ampholyte).
    → à la place, l'élève commet cette erreur : Répond « neutre ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `acidite-des-sols__Q4__003`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q4__004`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Amphotère (ampholyte).
    → à la place, l'élève commet cette erreur : Répond « neutre ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q4__005`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Amphotère (ampholyte).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide d'un couple et base de l'autre.

### Fiche `acidite-des-sols__Q4__006`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide d'un couple et base de l'autre.

### Fiche `acidite-des-sols__Q4__007`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Amphotère (ampholyte).
    → à la place, l'élève commet cette erreur : Répond « neutre ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide d'un couple et base de l'autre.

### Fiche `acidite-des-sols__Q4__008`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Amphotère (ampholyte).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `acidite-des-sols__Q4__009`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide d'un couple et base de l'autre.

### Fiche `acidite-des-sols__Q4__010`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide d'un couple et base de l'autre.

### Fiche `acidite-des-sols__Q4__011`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Amphotère (ampholyte).
    → à la place, l'élève commet cette erreur : Répond « neutre ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `acidite-des-sols__Q4__012`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q4__013`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Amphotère (ampholyte).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide d'un couple et base de l'autre.

### Fiche `acidite-des-sols__Q4__014`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide d'un couple et base de l'autre.

### Fiche `acidite-des-sols__Q4__015`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Amphotère (ampholyte).
    → à la place, l'élève commet cette erreur : Répond « neutre ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q4__016`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q4__017`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q5__002`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q5__003`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q5__004`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).
    → à la place, l'élève commet cette erreur : Fait apparaître [H2O].

### Fiche `acidite-des-sols__Q5__005`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
