# Lot 021 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_021.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Combustible MOX pour limiter les déchets nucléaires
Contexte et données : Âge de la Terre : 4,5 milliards d'années ; M(Pu239) = 239 g/mol ; NA = 6,02×10^23 mol^−1. Demi-vies : U(238,92) 4,5×10^9 ans ; U(235,92) 7,04×10^8 ans ; Pu(239,94) 24 110 ans ; Np(235,93) 396 jours ; Ba(140,56) 12,8 jours ; Pu(235,94) 25 min ; Kr(93,36) 1,3 s. Fission : U(235,92) + n → Kr(93,36) + Ba(140,56) + 3n. U238 capture un neutron pour donner U239, qui subit deux désintégrations β− successives jusqu'à Pu239 (passage par le neptunium Np, Z = 93). Pu(239,94) → U(235,92) + He(4,2). N(t) = N0·e^(−λt). A = λ·N (Bq). Classification des déchets : vie longue si demi-vie > 31 ans ; haute activité HA si > 10^6 Bq/g ; pour HA et vie longue : pas encore de filière opérationnelle (stockage profond à l'étude).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__012`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__013`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Répond β+.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__014`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__015`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__016`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__017`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__002`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__003`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__004`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2 injecté dans la loi.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__005`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Garde t1/2 en années (λ ≈ 2,9×10^−5).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__006`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : λ = t1/2/ln2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__007`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2 injecté dans la loi.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__008`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__009`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2 injecté dans la loi.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Garde t1/2 en années (λ ≈ 2,9×10^−5).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__010`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__011`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__012`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Garde t1/2 en années (λ ≈ 2,9×10^−5).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__013`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__014`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : λ = t1/2/ln2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Garde t1/2 en années (λ ≈ 2,9×10^−5).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__015`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Garde t1/2 en années (λ ≈ 2,9×10^−5).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__016`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2 injecté dans la loi.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__017`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2 injecté dans la loi.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Garde t1/2 en années (λ ≈ 2,9×10^−5).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__002`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·NA·m/M pour 1 g.
    → à la place, l'élève commet cette erreur : Oublie la constante d'Avogadro (N = m/M).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 2,3×10^9 Bq/g : haute activité.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de filière opérationnelle : intérêt du recyclage en MOX.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__003`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vie longue (24 110 ans > 31 ans).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·NA·m/M pour 1 g.
    → à la place, l'élève commet cette erreur : Oublie la constante d'Avogadro (N = m/M).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 2,3×10^9 Bq/g : haute activité.
    → à la place, l'élève commet cette erreur : Classe le plutonium en faible activité.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Conclusion sans lien avec la gestion des déchets.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__004`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·NA·m/M pour 1 g.
    → à la place, l'élève commet cette erreur : Oublie la constante d'Avogadro (N = m/M).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 2,3×10^9 Bq/g : haute activité.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__005`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vie longue (24 110 ans > 31 ans).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·NA·m/M pour 1 g.
    → à la place, l'élève commet cette erreur : Oublie la constante d'Avogadro (N = m/M).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 2,3×10^9 Bq/g : haute activité.
    → à la place, l'élève commet cette erreur : Classe le plutonium en faible activité.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Conclusion sans lien avec la gestion des déchets.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__006`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vie longue (24 110 ans > 31 ans).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·NA·m/M pour 1 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 2,3×10^9 Bq/g : haute activité.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de filière opérationnelle : intérêt du recyclage en MOX.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__007`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·NA·m/M pour 1 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 2,3×10^9 Bq/g : haute activité.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de filière opérationnelle : intérêt du recyclage en MOX.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__008`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·NA·m/M pour 1 g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 2,3×10^9 Bq/g : haute activité.
    → à la place, l'élève commet cette erreur : Classe le plutonium en faible activité.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de filière opérationnelle : intérêt du recyclage en MOX.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__009`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·NA·m/M pour 1 g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 2,3×10^9 Bq/g : haute activité.
    → à la place, l'élève commet cette erreur : Classe le plutonium en faible activité.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Conclusion sans lien avec la gestion des déchets.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__010`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vie longue (24 110 ans > 31 ans).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·NA·m/M pour 1 g.
    → à la place, l'élève commet cette erreur : Oublie la constante d'Avogadro (N = m/M).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 2,3×10^9 Bq/g : haute activité.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Conclusion sans lien avec la gestion des déchets.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__011`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·NA·m/M pour 1 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 2,3×10^9 Bq/g : haute activité.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__012`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·NA·m/M pour 1 g.
    → à la place, l'élève commet cette erreur : Oublie la constante d'Avogadro (N = m/M).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 2,3×10^9 Bq/g : haute activité.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Conclusion sans lien avec la gestion des déchets.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__013`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vie longue (24 110 ans > 31 ans).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·NA·m/M pour 1 g.
    → à la place, l'élève commet cette erreur : Oublie la constante d'Avogadro (N = m/M).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 2,3×10^9 Bq/g : haute activité.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Conclusion sans lien avec la gestion des déchets.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__014`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·NA·m/M pour 1 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 2,3×10^9 Bq/g : haute activité.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de filière opérationnelle : intérêt du recyclage en MOX.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__015`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vie longue (24 110 ans > 31 ans).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·NA·m/M pour 1 g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 2,3×10^9 Bq/g : haute activité.
    → à la place, l'élève commet cette erreur : Classe le plutonium en faible activité.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Conclusion sans lien avec la gestion des déchets.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__016`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·NA·m/M pour 1 g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 2,3×10^9 Bq/g : haute activité.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Conclusion sans lien avec la gestion des déchets.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__017`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vie longue (24 110 ans > 31 ans).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = λ·NA·m/M pour 1 g.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 2,3×10^9 Bq/g : haute activité.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de filière opérationnelle : intérêt du recyclage en MOX.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

---
## Exercice : Contrôle d'un médicament (ibuprofène)
Contexte et données : Boîte d'ibuprofène étiquetée 200 mg. L'ibuprofène possède un groupe carboxyle (acide carboxylique), noté R–COOH. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; C=O acide carboxylique 1 680–1 710 cm^−1 (forte). Le spectre de l'échantillon montre une bande large autour de 3 000 cm^−1 et une bande forte et fine vers 1 700 cm^−1. Protocole : l'ibuprofène d'un comprimé est mis dans une fiole de 100 mL ; on en prélève 20 mL, on ajoute 50 mL d'eau et 5 gouttes de rouge de crésol ; titrage par la soude Cb = 2,5×10^−2 mol/L. M(ibuprofène) = 206,28 g/mol ; pKA = 4,91 ; pH à l'équivalence ≈ 8,1 ; zone de virage du rouge de crésol : 7,2–8,8 ; virage à Vb,eq = 15,5 mL. L'ibuprofène est commercialisé en 100, 200 ou 400 mg.

### Fiche `controle-d-un-medicament__Q2__002`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q2__003`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle.
    → à la place, l'élève commet cette erreur : Nomme le groupe « hydroxyle ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q2__004`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q2__005`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q2__006`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q2__007`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des acides carboxyliques.
    → à la place, l'élève commet cette erreur : Famille des alcools ou des cétones.

### Fiche `controle-d-un-medicament__Q2__008`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des acides carboxyliques.
    → à la place, l'élève commet cette erreur : Famille des alcools ou des cétones.

### Fiche `controle-d-un-medicament__Q2__009`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q2__010`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des acides carboxyliques.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `controle-d-un-medicament__Q2__011`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q2__012`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des acides carboxyliques.
    → à la place, l'élève commet cette erreur : Famille des alcools ou des cétones.

### Fiche `controle-d-un-medicament__Q2__013`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des acides carboxyliques.
