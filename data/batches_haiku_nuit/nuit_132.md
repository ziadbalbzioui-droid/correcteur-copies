# Lot 132 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_132.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__010`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__011`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__012`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ClO− prédomine.
    → à la place, l'élève commet cette erreur : Répond HClO.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__013`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ClO− prédomine.
    → à la place, l'élève commet cette erreur : Répond HClO.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__014`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__015`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
    → à la place, l'élève commet cette erreur : Affirme sans comparer au pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__016`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q2__017`
Question Q2 (0,5 pt) : Indiquer l'espèce prédominante dans l'eau de Javel.
Corrigé (pour toi seulement) : pH ≈ 12 > 7,5 : ClO− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : pH de l'eau de Javel (11,5–12,5) > pKA = 7,5.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ClO− prédomine.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__002`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO largement majoritaire.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__003`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__004`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO largement majoritaire.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__005`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison pH ≪ pKA.
    → à la place, l'élève commet cette erreur : Compare au pH de l'eau de Javel.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__006`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO largement majoritaire.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__007`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__008`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__009`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__010`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO largement majoritaire.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__011`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__012`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison pH ≪ pKA.
    → à la place, l'élève commet cette erreur : Compare au pH de l'eau de Javel.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__013`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison pH ≪ pKA.
    → à la place, l'élève commet cette erreur : Compare au pH de l'eau de Javel.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO largement majoritaire.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__014`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__015`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : HClO largement majoritaire.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__016`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q3__017`
Question Q3 (0,5 pt) : Justifier que, dans Sm (pH ≈ 0), les ions hypochlorite ont presque tous été transformés en HClO.
Corrigé (pour toi seulement) : pH ≈ 0 ≪ pKA = 7,5 : la forme acide HClO prédomine très largement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison pH ≪ pKA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : HClO largement majoritaire.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__002`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2 devant HClO.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).
    → à la place, l'élève commet cette erreur : Électrons du mauvais côté.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__003`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2 devant HClO.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).
    → à la place, l'élève commet cette erreur : Électrons du mauvais côté.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__004`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cl2 + 2e− = 2Cl−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de Cl, O, H dans la demi-équation de HClO.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la charge (2H+, 2e−).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__005`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cl2 + 2e− = 2Cl−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de Cl, O, H dans la demi-équation de HClO.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la charge (2H+, 2e−).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__006`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2 devant HClO.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).
    → à la place, l'élève commet cette erreur : Électrons du mauvais côté.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__007`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cl2 + 2e− = 2Cl−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de Cl, O, H dans la demi-équation de HClO.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la charge (2H+, 2e−).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__008`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cl2 + 2e− = 2Cl−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de Cl, O, H dans la demi-équation de HClO.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la charge (2H+, 2e−).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__009`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).
    → à la place, l'élève commet cette erreur : Électrons du mauvais côté.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__010`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2 devant HClO.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).
    → à la place, l'élève commet cette erreur : Électrons du mauvais côté.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__011`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2 devant HClO.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la charge (2H+, 2e−).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__012`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__013`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de Cl, O, H dans la demi-équation de HClO.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).
    → à la place, l'élève commet cette erreur : Électrons du mauvais côté.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__014`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cl2 + 2e− = 2Cl−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2 devant HClO.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la charge (2H+, 2e−).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__015`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cl2 + 2e− = 2Cl−.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de Cl, O, H dans la demi-équation de HClO.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la charge (2H+, 2e−).
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__016`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cl2 + 2e− = 2Cl−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de Cl, O, H dans la demi-équation de HClO.
    → à la place, l'élève commet cette erreur : Oublie le coefficient 2 devant HClO.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la charge (2H+, 2e−).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q4__017`
Question Q4 (0,75 pt) : Écrire les demi-équations redox des couples Cl2/Cl− et HClO/Cl2 en milieu acide.
Corrigé (pour toi seulement) : Cl2 + 2e− = 2Cl− ; 2HClO + 2H+ + 2e− = Cl2 + 2H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cl2 + 2e− = 2Cl−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de Cl, O, H dans la demi-équation de HClO.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la charge (2H+, 2e−).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__002`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Additionne sans éliminer les électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__003`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Additionne sans éliminer les électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__004`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Additionne sans éliminer les électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Simplification jusqu'à l'équation donnée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__005`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Additionne sans éliminer les électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Simplification jusqu'à l'équation donnée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__006`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec élimination des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__007`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec élimination des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__008`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec élimination des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Simplification jusqu'à l'équation donnée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__009`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec élimination des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Simplification jusqu'à l'équation donnée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__010`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q5__011`
Question Q5 (0,5 pt) : En déduire l'équation globale Cl− + HClO + H3O+ ⇄ Cl2 + 2H2O.
Corrigé (pour toi seulement) : Somme des demi-équations (2Cl− = Cl2 + 2e− et 2HClO + 2H+ + 2e− = Cl2 + 2H2O), division par 2, puis H+ + H2O = H3O+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec élimination des électrons.
    → à la place, l'élève commet cette erreur : Additionne sans éliminer les électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Simplification jusqu'à l'équation donnée.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
