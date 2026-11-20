# Lot 009 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_009.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Au bonheur des hippocampes
Contexte et données : Aquarium fermé par un couvercle, parois et couvercle en plexiglas : H = 0,40 m ; L = 0,60 m ; P = 0,40 m ; épaisseur e = 8,0×10^−3 m ; λPMMA = 0,17 W·m^−1·°C^−1. Eau souhaitée à 26 °C (hippocampes : entre 24 et 28 °C) ; air ambiant constant à 20 °C. Φ = Δθ/Rth ; Rth = e/(ST·λ) ; conduction par les 4 parois latérales et le couvercle seulement (pas le fond). Puissance solaire absorbée PS ≈ 30 W, chauffage électrique coupé. Équation : m·c·dθ/dt + θ/Rth = θair/Rth + PS ; solution θ(t) = θ0·e^(−t/τ) + (θair + Rth·PS)·(1 − e^(−t/τ)), τ = m·c·Rth. Données : m = 100 kg ; c = 3 930 J·kg^−1·°C^−1 ; θ0 = 26 °C ; Rth = 0,046 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__004`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ST = 1,04 m².
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rth ≈ 4,5×10^−2 °C/W.
    → à la place, l'élève commet cette erreur : e laissée en mm.

### Fiche `au-bonheur-des-hippocampes__Q3__005`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rth ≈ 4,5×10^−2 °C/W.
    → à la place, l'élève commet cette erreur : e laissée en mm.

### Fiche `au-bonheur-des-hippocampes__Q3__006`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__007`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
    → à la place, l'élève commet cette erreur : Compte aussi le fond (ST = 1,28 m²).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ST = 1,04 m².
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rth ≈ 4,5×10^−2 °C/W.
    → à la place, l'élève commet cette erreur : e laissée en mm.

### Fiche `au-bonheur-des-hippocampes__Q3__008`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__009`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rth ≈ 4,5×10^−2 °C/W.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `au-bonheur-des-hippocampes__Q3__010`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
    → à la place, l'élève commet cette erreur : Ne compte que le couvercle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__011`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rth ≈ 4,5×10^−2 °C/W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `au-bonheur-des-hippocampes__Q3__012`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
    → à la place, l'élève commet cette erreur : Compte aussi le fond (ST = 1,28 m²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__013`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__014`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__015`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ST = 1,04 m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__016`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ST = 1,04 m².
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q3__017`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q4__002`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance de chauffage = flux perdu (régime permanent).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pth = 6/0,046 ≈ 130 W.
    → à la place, l'élève commet cette erreur : Utilise Δθ = 26 °C.

### Fiche `au-bonheur-des-hippocampes__Q4__003`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance de chauffage = flux perdu (régime permanent).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__004`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance de chauffage = flux perdu (régime permanent).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pth = 6/0,046 ≈ 130 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `au-bonheur-des-hippocampes__Q4__005`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance de chauffage = flux perdu (régime permanent).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__006`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance de chauffage = flux perdu (régime permanent).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__007`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance de chauffage = flux perdu (régime permanent).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__008`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance de chauffage = flux perdu (régime permanent).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__009`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance de chauffage = flux perdu (régime permanent).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__010`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance de chauffage = flux perdu (régime permanent).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__011`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance de chauffage = flux perdu (régime permanent).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__012`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance de chauffage = flux perdu (régime permanent).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__013`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance de chauffage = flux perdu (régime permanent).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pth = 6/0,046 ≈ 130 W.
    → à la place, l'élève commet cette erreur : Utilise Δθ = 26 °C.

### Fiche `au-bonheur-des-hippocampes__Q4__014`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance de chauffage = flux perdu (régime permanent).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__015`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance de chauffage = flux perdu (régime permanent).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__016`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance de chauffage = flux perdu (régime permanent).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q4__017`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance de chauffage = flux perdu (régime permanent).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pth = 6/0,046 ≈ 130 W.
    → à la place, l'élève commet cette erreur : Calcule Δθ × Rth.

### Fiche `au-bonheur-des-hippocampes__Q5__002`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 30 W < 130 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q5__003`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 30 W < 130 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La température baisse.
    → à la place, l'élève commet cette erreur : Dit que la température augmente grâce au Soleil.

### Fiche `au-bonheur-des-hippocampes__Q5__004`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Aucune comparaison.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La température baisse.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `au-bonheur-des-hippocampes__Q5__005`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 30 W < 130 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q5__006`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Aucune comparaison.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La température baisse.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `au-bonheur-des-hippocampes__Q5__007`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Aucune comparaison.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q5__008`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 30 W < 130 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La température baisse.
    → à la place, l'élève commet cette erreur : Dit que la température augmente grâce au Soleil.

### Fiche `au-bonheur-des-hippocampes__Q5__009`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q5__010`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q5__011`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q5__012`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 30 W < 130 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La température baisse.
    → à la place, l'élève commet cette erreur : Dit que la température augmente grâce au Soleil.

### Fiche `au-bonheur-des-hippocampes__Q5__013`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 30 W < 130 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q5__014`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 30 W < 130 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La température baisse.
    → à la place, l'élève commet cette erreur : Dit que la température augmente grâce au Soleil.

### Fiche `au-bonheur-des-hippocampes__Q5__015`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Aucune comparaison.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q5__016`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q5__017`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Aucune comparaison.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La température baisse.
    → à la place, l'élève commet cette erreur : Dit que la température augmente grâce au Soleil.

### Fiche `au-bonheur-des-hippocampes__Q6__002`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Inclut le chauffage électrique (pourtant coupé).

### Fiche `au-bonheur-des-hippocampes__Q6__003`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PS reçue du Soleil (rayonnement).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Inclut le chauffage électrique (pourtant coupé).

### Fiche `au-bonheur-des-hippocampes__Q6__004`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance perdue vers l'air ambiant à travers les parois.

### Fiche `au-bonheur-des-hippocampes__Q6__005`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
