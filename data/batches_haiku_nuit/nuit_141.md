# Lot 141 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_141.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Phytoremédiation
Contexte et données : Dépollution d'un sol viticole contenant du cuivre. M(Cu) = 63,5 g/mol ; teneur limite pour l'agriculture biologique mt = 150 mg/kg de terre ; masse de cuivre extraite par cycle de culture me = 90 mg/kg. Protocole : 1 kg de terre dans 1 L d'eau, filtration, solution S0 (1 L). V1 = 50,0 mL de S0 + iodure de potassium en excès : 2Cu2+ + 4I− → 2CuI(s) + I2. Le diiode est titré par le thiosulfate c2 = 2,0×10^−2 mol/L : I2 + 2S2O3^2− → 2I− + S4O6^2− ; VE = 15,0 mL.

### Fiche `phytoremediation__Q6__012`
Question Q6 (0,75 pt) : Calculer la masse de cuivre présente dans 1 kg de terre.
Corrigé (pour toi seulement) : S0 (1 L) = 20×V1 : m = 20×3,0×10^−4×63,5 ≈ 0,38 g (381 mg).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 20 (1 L / 50 mL).
    → à la place, l'élève commet cette erreur : Oublie le facteur 20 (19 mg).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = n·M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,38 g.

### Fiche `phytoremediation__Q6__013`
Question Q6 (0,75 pt) : Calculer la masse de cuivre présente dans 1 kg de terre.
Corrigé (pour toi seulement) : S0 (1 L) = 20×V1 : m = 20×3,0×10^−4×63,5 ≈ 0,38 g (381 mg).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 20 (1 L / 50 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = n·M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,38 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `phytoremediation__Q6__014`
Question Q6 (0,75 pt) : Calculer la masse de cuivre présente dans 1 kg de terre.
Corrigé (pour toi seulement) : S0 (1 L) = 20×V1 : m = 20×3,0×10^−4×63,5 ≈ 0,38 g (381 mg).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 20 (1 L / 50 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = n·M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,38 g.

### Fiche `phytoremediation__Q6__015`
Question Q6 (0,75 pt) : Calculer la masse de cuivre présente dans 1 kg de terre.
Corrigé (pour toi seulement) : S0 (1 L) = 20×V1 : m = 20×3,0×10^−4×63,5 ≈ 0,38 g (381 mg).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 20 (1 L / 50 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = n·M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,38 g.

### Fiche `phytoremediation__Q6__016`
Question Q6 (0,75 pt) : Calculer la masse de cuivre présente dans 1 kg de terre.
Corrigé (pour toi seulement) : S0 (1 L) = 20×V1 : m = 20×3,0×10^−4×63,5 ≈ 0,38 g (381 mg).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 20 (1 L / 50 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = n·M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,38 g.

### Fiche `phytoremediation__Q6__017`
Question Q6 (0,75 pt) : Calculer la masse de cuivre présente dans 1 kg de terre.
Corrigé (pour toi seulement) : S0 (1 L) = 20×V1 : m = 20×3,0×10^−4×63,5 ≈ 0,38 g (381 mg).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 20 (1 L / 50 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = n·M.
    → à la place, l'élève commet cette erreur : m = n/M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,38 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `phytoremediation__Q7__002`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mêmes unités (mg/kg).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 2,6.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nmin = 3.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `phytoremediation__Q7__003`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Divise 381 par 90 sans retirer 150 (≈ 4,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mêmes unités (mg/kg).
    → à la place, l'élève commet cette erreur : Mélange g et mg.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 2,6.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nmin = 3.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `phytoremediation__Q7__004`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse à extraire = masse présente − 150 mg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mêmes unités (mg/kg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Arrondi à l'entier supérieur.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nmin = 3.

### Fiche `phytoremediation__Q7__005`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mêmes unités (mg/kg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nmin = 3.

### Fiche `phytoremediation__Q7__006`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Divise 381 par 90 sans retirer 150 (≈ 4,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mêmes unités (mg/kg).
    → à la place, l'élève commet cette erreur : Mélange g et mg.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 2,6.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Arrondi à l'entier supérieur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nmin = 3.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `phytoremediation__Q7__007`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mêmes unités (mg/kg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nmin = 3.

### Fiche `phytoremediation__Q7__008`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse à extraire = masse présente − 150 mg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mêmes unités (mg/kg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Arrondi à l'entier supérieur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nmin = 3.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `phytoremediation__Q7__009`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse à extraire = masse présente − 150 mg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mêmes unités (mg/kg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Arrondi à l'entier supérieur.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nmin = 3.

### Fiche `phytoremediation__Q7__010`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Divise 381 par 90 sans retirer 150 (≈ 4,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mêmes unités (mg/kg).
    → à la place, l'élève commet cette erreur : Mélange g et mg.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Arrondi à l'entier supérieur.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nmin = 3.

### Fiche `phytoremediation__Q7__011`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mêmes unités (mg/kg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nmin = 3.

### Fiche `phytoremediation__Q7__012`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Divise 381 par 90 sans retirer 150 (≈ 4,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mêmes unités (mg/kg).
    → à la place, l'élève commet cette erreur : Mélange g et mg.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Arrondi à l'entier supérieur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nmin = 3.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `phytoremediation__Q7__013`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Divise 381 par 90 sans retirer 150 (≈ 4,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mêmes unités (mg/kg).
    → à la place, l'élève commet cette erreur : Mélange g et mg.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nmin = 3.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `phytoremediation__Q7__014`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Divise 381 par 90 sans retirer 150 (≈ 4,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mêmes unités (mg/kg).
    → à la place, l'élève commet cette erreur : Mélange g et mg.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 2,6.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nmin = 3.

### Fiche `phytoremediation__Q7__015`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse à extraire = masse présente − 150 mg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mêmes unités (mg/kg).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 2,6.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
    → à la place, l'élève commet cette erreur : Arrondit à 2.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nmin = 3.

### Fiche `phytoremediation__Q7__016`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mêmes unités (mg/kg).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 2,6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nmin = 3.

### Fiche `phytoremediation__Q7__017`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mêmes unités (mg/kg).
    → à la place, l'élève commet cette erreur : Mélange g et mg.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Arrondi à l'entier supérieur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nmin = 3.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

---
## Exercice : Points de règlement au tennis de table
Contexte et données : Balle de 2,7 g, diamètre 40 mm ; g = 9,81 N/kg. Article 2.6.2 : la balle lancée verticalement doit s'élever d'au moins 16 cm. Article 2.1.3 : lâchée de 30 cm, la balle doit rebondir d'environ 23 cm. Balle ponctuelle M, frottements négligés, référentiel terrestre galiléen, axes Ox horizontal et Oy vertical vers le haut. Figure 2 : la chronophotographie du lancer montre un mouvement vertical vers le haut. Figure 3 : v(t) est une droite décroissante passant par A(0 ms ; 3,2 m/s) et B(300 ms ; 0,2 m/s). À t = 0, M est en O avec la vitesse v0. Programme python 1, ligne 6 : v_0 = np.sqrt(2*g*h_max) ; python 2, ligne 8 à compléter : v_ini = … (en km/h). Figure 6 (chute depuis 30 cm puis rebond à t = 0,24 s) : pendant la chute, les ronds (⚫) croissent depuis 0, les triangles (▲) décroissent et les carrés (■) restent constants. Après le rebond : t = 0,27 s : Ec = 5,4 mJ, Epp = 1,3 mJ ; t = 0,29 s : Ec = 4,5 mJ, Epp = 2,2 mJ ; t = 0,32 s : Ec = Epp = 3,4 mJ. Cinémomètre Doppler placé face au joueur : f0 = 24,125 GHz ; |Δf| = 2·f0·v/c ; mesure |Δf| = 4 470 Hz ; record du monde du smash : 112,5 km/h.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__002`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__003`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
    → à la place, l'élève commet cette erreur : Oublie la racine.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__004`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__005`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
    → à la place, l'élève commet cette erreur : Oublie la racine.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__006`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__007`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `points-de-reglement-au-tennis-de-table__Q10__008`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__009`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__010`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__011`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
    → à la place, l'élève commet cette erreur : Oublie la racine.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `points-de-reglement-au-tennis-de-table__Q10__012`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `points-de-reglement-au-tennis-de-table__Q10__013`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__014`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__015`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__016`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__017`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__002`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__003`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Multiplie par 3 600.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__004`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__005`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Divise par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__006`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__007`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Multiplie par 3 600.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__008`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Divise par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__009`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__010`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__011`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Divise par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__012`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__013`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
