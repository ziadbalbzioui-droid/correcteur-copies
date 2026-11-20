# Lot 000 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_000.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `acidite-des-sols__Q10__002`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = m/M.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 0,200 L.
    → à la place, l'élève commet cette erreur : V = 200 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__003`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (1,69×10^−2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = m/M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 0,200 L.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__004`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (1,69×10^−2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = m/M.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,38×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `acidite-des-sols__Q10__005`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (1,69×10^−2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = m/M.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 0,200 L.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__006`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(HO−) = 2·n(Ca(OH)2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = m/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__007`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (1,69×10^−2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = m/M.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__008`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (1,69×10^−2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = m/M.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 0,200 L.
    → à la place, l'élève commet cette erreur : V = 200 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,38×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `acidite-des-sols__Q10__009`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(HO−) = 2·n(Ca(OH)2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = m/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,38×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `acidite-des-sols__Q10__010`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (1,69×10^−2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = m/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,38×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `acidite-des-sols__Q10__011`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(HO−) = 2·n(Ca(OH)2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = m/M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 0,200 L.
    → à la place, l'élève commet cette erreur : V = 200 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__012`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (1,69×10^−2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = m/M.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__013`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(HO−) = 2·n(Ca(OH)2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = m/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__014`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = m/M.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__015`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(HO−) = 2·n(Ca(OH)2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = m/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q10__016`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(HO−) = 2·n(Ca(OH)2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = m/M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V = 0,200 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,38×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `acidite-des-sols__Q10__017`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (1,69×10^−2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = m/M.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 0,200 L.
    → à la place, l'élève commet cette erreur : V = 200 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,38×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `acidite-des-sols__Q11__002`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = Ke/[HO−].
    → à la place, l'élève commet cette erreur : Ignore Ke.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH ≈ 12,5.
    → à la place, l'élève commet cette erreur : Calcule −log[HO−] = 1,5.

### Fiche `acidite-des-sols__Q11__003`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH ≈ 12,5.
    → à la place, l'élève commet cette erreur : Calcule −log[HO−] = 1,5.

### Fiche `acidite-des-sols__Q11__004`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__005`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__006`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = Ke/[HO−].
    → à la place, l'élève commet cette erreur : Ignore Ke.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__007`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = Ke/[HO−].
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__008`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = Ke/[HO−].
    → à la place, l'élève commet cette erreur : Ignore Ke.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH ≈ 12,5.
    → à la place, l'élève commet cette erreur : Calcule −log[HO−] = 1,5.

### Fiche `acidite-des-sols__Q11__009`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH ≈ 12,5.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `acidite-des-sols__Q11__010`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__011`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = Ke/[HO−].
    → à la place, l'élève commet cette erreur : Ignore Ke.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__012`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = Ke/[HO−].
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__013`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = Ke/[HO−].
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__014`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__015`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__016`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : pOH = 1,47 puis pH = 14 − pOH.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__017`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : pOH = 1,47 puis pH = 14 − pOH.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q12__002`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__003`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité pour la parcelle entière.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca(OH)2) = n(Ca2+).
    → à la place, l'élève commet cette erreur : n(Ca(OH)2) = n(Ca2+)/2.
- C7 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 2,6 t.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__004`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__005`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__006`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca(OH)2) = n(Ca2+).
    → à la place, l'élève commet cette erreur : n(Ca(OH)2) = n(Ca2+)/2.
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__007`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__008`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion des tonnes en g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 2,6 t.
- C8 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__009`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de sol 1,4×10^3 t (e = 0,100 m).
    → à la place, l'élève commet cette erreur : e = 10,0 m (cm non converti).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité pour la parcelle entière.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca(OH)2) = n(Ca2+).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur la vraisemblance.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `acidite-des-sols__Q12__010`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__011`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,5 mmol pour 100 g lus à pH 6,50.
    → à la place, l'élève commet cette erreur : Lit la quantité pour pH = 5.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion des tonnes en g.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité pour la parcelle entière.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca2+) ≈ 3,5×10^4 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca(OH)2) = n(Ca2+).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C7 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 2,6 t.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C8 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur la vraisemblance.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `acidite-des-sols__Q12__012`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de sol 1,4×10^3 t (e = 0,100 m).
    → à la place, l'élève commet cette erreur : e = 10,0 m (cm non converti).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,5 mmol pour 100 g lus à pH 6,50.
    → à la place, l'élève commet cette erreur : Lit la quantité pour pH = 5.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion des tonnes en g.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca2+) ≈ 3,5×10^4 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__013`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité pour la parcelle entière.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca(OH)2) = n(Ca2+).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__014`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion des tonnes en g.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité pour la parcelle entière.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca2+) ≈ 3,5×10^4 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 2,6 t.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__015`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de sol 1,4×10^3 t (e = 0,100 m).
    → à la place, l'élève commet cette erreur : e = 10,0 m (cm non converti).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,5 mmol pour 100 g lus à pH 6,50.
    → à la place, l'élève commet cette erreur : Lit la quantité pour pH = 5.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion des tonnes en g.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité pour la parcelle entière.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca2+) ≈ 3,5×10^4 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca(OH)2) = n(Ca2+).
    → à la place, l'élève commet cette erreur : n(Ca(OH)2) = n(Ca2+)/2.
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__016`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité pour la parcelle entière.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca(OH)2) = n(Ca2+).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q12__017`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse de sol 1,4×10^3 t (e = 0,100 m).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la vraisemblance.

### Fiche `acidite-des-sols__Q2__002`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide carboxylique.
    → à la place, l'élève commet cette erreur : Répond « alcool ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : cède un proton H+.

### Fiche `acidite-des-sols__Q2__003`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : cède un proton H+.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
