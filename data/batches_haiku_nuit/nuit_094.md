# Lot 094 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_094.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le gallate de propyle
Contexte et données : Synthèse du gallate de propyle (E310) à partir d'acide gallique et de propan-1-ol, en présence d'ions H+ (indiqués au-dessus de la flèche). Le groupe carboxyle de l'acide gallique devient un groupe ester. Mécanisme en 5 étapes : l'espèce A, formée à l'étape 4, est consommée à une étape suivante. Teneur maximale autorisée : 200 mg par kg d'aliment. M(acide gallique) = 170,1 g/mol ; M(gallate de propyle) = 212,2 g/mol ; ρ(huile d'olive) = 0,91 kg/L ; propan-1-ol en excès ; rendement 60 % ; stœchiométrie 1:1.

### Fiche `le-gallate-de-propyle__Q1__014`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Cite les groupes hydroxyle du cycle (non modifiés).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `le-gallate-de-propyle__Q1__015`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Cite les groupes hydroxyle du cycle (non modifiés).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme la famille « éther ».

### Fiche `le-gallate-de-propyle__Q1__016`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme la famille « éther ».

### Fiche `le-gallate-de-propyle__Q1__017`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.

### Fiche `le-gallate-de-propyle__Q4__002`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `le-gallate-de-propyle__Q4__003`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : absent du bilan / accélère la réaction.

### Fiche `le-gallate-de-propyle__Q4__004`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `le-gallate-de-propyle__Q4__005`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `le-gallate-de-propyle__Q4__006`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `le-gallate-de-propyle__Q4__007`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `le-gallate-de-propyle__Q4__008`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Catalyseur.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : absent du bilan / accélère la réaction.

### Fiche `le-gallate-de-propyle__Q4__009`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : absent du bilan / accélère la réaction.

### Fiche `le-gallate-de-propyle__Q4__010`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.

### Fiche `le-gallate-de-propyle__Q4__011`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Catalyseur.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : absent du bilan / accélère la réaction.

### Fiche `le-gallate-de-propyle__Q4__012`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `le-gallate-de-propyle__Q4__013`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `le-gallate-de-propyle__Q4__014`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : absent du bilan / accélère la réaction.

### Fiche `le-gallate-de-propyle__Q4__015`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `le-gallate-de-propyle__Q4__016`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Catalyseur.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : absent du bilan / accélère la réaction.

### Fiche `le-gallate-de-propyle__Q4__017`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : absent du bilan / accélère la réaction.

### Fiche `le-gallate-de-propyle__Q5__002`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmenter le rendement.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `le-gallate-de-propyle__Q5__003`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__004`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__005`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmenter le rendement.
    → à la place, l'élève commet cette erreur : Dit que l'excès accélère la réaction (seule justification).

### Fiche `le-gallate-de-propyle__Q5__006`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__007`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__008`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__009`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__010`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmenter le rendement.
    → à la place, l'élève commet cette erreur : Dit que l'excès accélère la réaction (seule justification).

### Fiche `le-gallate-de-propyle__Q5__011`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__012`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__013`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmenter le rendement.
    → à la place, l'élève commet cette erreur : Dit que l'excès accélère la réaction (seule justification).

### Fiche `le-gallate-de-propyle__Q5__014`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__015`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__016`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q5__017`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q6__002`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(huile) = 455 kg et m(gallate) = 91 g.
    → à la place, l'élève commet cette erreur : Oublie la masse volumique (500 kg).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(gallate) ≈ 0,43 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du rendement : division par 0,60.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(acide gallique) ≈ 120 g, avec un commentaire.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-gallate-de-propyle__Q6__003`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(huile) = 455 kg et m(gallate) = 91 g.
    → à la place, l'élève commet cette erreur : Oublie la masse volumique (500 kg).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du rendement : division par 0,60.
    → à la place, l'élève commet cette erreur : Multiplie par 0,60 au lieu de diviser.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(acide gallique) ≈ 120 g, avec un commentaire.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-gallate-de-propyle__Q6__004`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du rendement : division par 0,60.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(acide gallique) ≈ 120 g, avec un commentaire.

### Fiche `le-gallate-de-propyle__Q6__005`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(huile) = 455 kg et m(gallate) = 91 g.
    → à la place, l'élève commet cette erreur : Oublie la masse volumique (500 kg).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(gallate) ≈ 0,43 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du rendement : division par 0,60.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(acide gallique) ≈ 120 g, avec un commentaire.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-gallate-de-propyle__Q6__006`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du rendement : division par 0,60.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(acide gallique) ≈ 120 g, avec un commentaire.

### Fiche `le-gallate-de-propyle__Q6__007`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(huile) = 455 kg et m(gallate) = 91 g.
    → à la place, l'élève commet cette erreur : Oublie la masse volumique (500 kg).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du rendement : division par 0,60.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(acide gallique) ≈ 120 g, avec un commentaire.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-gallate-de-propyle__Q6__008`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(huile) = 455 kg et m(gallate) = 91 g.
    → à la place, l'élève commet cette erreur : Oublie la masse volumique (500 kg).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(gallate) ≈ 0,43 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du rendement : division par 0,60.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(acide gallique) ≈ 120 g, avec un commentaire.

### Fiche `le-gallate-de-propyle__Q6__009`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(huile) = 455 kg et m(gallate) = 91 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du rendement : division par 0,60.
    → à la place, l'élève commet cette erreur : Multiplie par 0,60 au lieu de diviser.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(acide gallique) ≈ 120 g, avec un commentaire.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-gallate-de-propyle__Q6__010`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(gallate) ≈ 0,43 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du rendement : division par 0,60.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(acide gallique) ≈ 120 g, avec un commentaire.

### Fiche `le-gallate-de-propyle__Q6__011`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(huile) = 455 kg et m(gallate) = 91 g.
    → à la place, l'élève commet cette erreur : Oublie la masse volumique (500 kg).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du rendement : division par 0,60.
    → à la place, l'élève commet cette erreur : Multiplie par 0,60 au lieu de diviser.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(acide gallique) ≈ 120 g, avec un commentaire.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-gallate-de-propyle__Q6__012`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du rendement : division par 0,60.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(acide gallique) ≈ 120 g, avec un commentaire.

### Fiche `le-gallate-de-propyle__Q6__013`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(gallate) ≈ 0,43 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du rendement : division par 0,60.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(acide gallique) ≈ 120 g, avec un commentaire.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-gallate-de-propyle__Q6__014`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du rendement : division par 0,60.
    → à la place, l'élève commet cette erreur : Multiplie par 0,60 au lieu de diviser.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(acide gallique) ≈ 120 g, avec un commentaire.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-gallate-de-propyle__Q6__015`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du rendement : division par 0,60.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(acide gallique) ≈ 120 g, avec un commentaire.
