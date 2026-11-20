# Lot 019 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_019.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Coloration de la laine
Contexte et données : Synthèse d'un colorant à partir d'acide sulfanilique (M = 173,2 g/mol) et de β-naphtol (M = 144,2 g/mol), avec l'acide nitreux HNO2 en excès ; colorant M = 328,3 g/mol ; stœchiométrie 1 : 1 : 1 entre acide sulfanilique, β-naphtol et colorant. Étape 1 du mécanisme : l'ion nitrite NO2− (oxygène porteur d'une charge négative et de doublets non liants) réagit avec H+. Masses introduites : 0,87 g d'acide sulfanilique et 0,72 g de β-naphtol ; masse obtenue 1,53 g. Spectre d'absorption du colorant : maximum vers 480 nm (bleu) ; sur le cercle chromatique, la couleur complémentaire du bleu est l'orange. Vinaigre à 8° : C0 attendue = 1,360 mol/L ; VA = 10,0 mL de vinaigre dilué 10 fois titrés par la soude CB = 0,10 mol/L (bleu de thymol) ; CH3COOH + HO− → CH3COO− + H2O. Douze titrages : VE1 = 13,50 mL ; les concentrations C vont de 1,350 à 1,375 mol/L. Propositions : moyenne 1,9155 / 1,3750 / 1,3621 ; écart-type 0,009 / 0,237 / 1,370. u(Cmoy) = σ/√n ; compatibilité : |x − xref|/u(x).

### Fiche `coloration-de-la-laine__Q9__008`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1,3621 et 0,009.

### Fiche `coloration-de-la-laine__Q9__009`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1,3621 et 0,009.

### Fiche `coloration-de-la-laine__Q9__010`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1,3621 et 0,009.
    → à la place, l'élève commet cette erreur : Choisit 1,3750 (valeur maximale).

### Fiche `coloration-de-la-laine__Q9__011`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1,3621 et 0,009.
    → à la place, l'élève commet cette erreur : Choisit 1,3750 (valeur maximale).

### Fiche `coloration-de-la-laine__Q9__012`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1,3621 et 0,009.

### Fiche `coloration-de-la-laine__Q9__013`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1,3621 et 0,009.

### Fiche `coloration-de-la-laine__Q9__014`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1,3621 et 0,009.

### Fiche `coloration-de-la-laine__Q9__015`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1,3621 et 0,009.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `coloration-de-la-laine__Q9__016`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1,3621 et 0,009.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `coloration-de-la-laine__Q9__017`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1,3621 et 0,009.

---
## Exercice : Combustible MOX pour limiter les déchets nucléaires
Contexte et données : Âge de la Terre : 4,5 milliards d'années ; M(Pu239) = 239 g/mol ; NA = 6,02×10^23 mol^−1. Demi-vies : U(238,92) 4,5×10^9 ans ; U(235,92) 7,04×10^8 ans ; Pu(239,94) 24 110 ans ; Np(235,93) 396 jours ; Ba(140,56) 12,8 jours ; Pu(235,94) 25 min ; Kr(93,36) 1,3 s. Fission : U(235,92) + n → Kr(93,36) + Ba(140,56) + 3n. U238 capture un neutron pour donner U239, qui subit deux désintégrations β− successives jusqu'à Pu239 (passage par le neptunium Np, Z = 93). Pu(239,94) → U(235,92) + He(4,2). N(t) = N0·e^(−λt). A = λ·N (Bq). Classification des déchets : vie longue si demi-vie > 31 ans ; haute activité HA si > 10^6 Bq/g ; pour HA et vie longue : pas encore de filière opérationnelle (stockage profond à l'étude).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__002`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 92 protons.
    → à la place, l'élève commet cette erreur : Inverse protons et neutrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__003`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 92 protons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 143 neutrons.
    → à la place, l'élève commet cette erreur : Annonce 235 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__004`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 92 protons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 143 neutrons.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__005`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 92 protons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__006`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 92 protons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__007`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 92 protons.
    → à la place, l'élève commet cette erreur : Inverse protons et neutrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 143 neutrons.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__008`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 92 protons.
    → à la place, l'élève commet cette erreur : Inverse protons et neutrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__009`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 92 protons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 143 neutrons.
    → à la place, l'élève commet cette erreur : Annonce 235 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__010`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 92 protons.
    → à la place, l'élève commet cette erreur : Inverse protons et neutrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__011`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 92 protons.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 143 neutrons.
    → à la place, l'élève commet cette erreur : Annonce 235 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__012`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 92 protons.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 143 neutrons.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__013`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 92 protons.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__014`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 92 protons.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__015`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 92 protons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 143 neutrons.
    → à la place, l'élève commet cette erreur : Annonce 235 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__016`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 92 protons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__017`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 92 protons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__002`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Uranium 238 seulement.
    → à la place, l'élève commet cette erreur : Cite aussi Np(235,93) ou Pu(235,94) (même nombre de masse).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__003`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__004`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__005`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__006`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__007`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__008`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Uranium 238 seulement.
    → à la place, l'élève commet cette erreur : Cite aussi Np(235,93) ou Pu(235,94) (même nombre de masse).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__009`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__010`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Uranium 238 seulement.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__011`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__012`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Uranium 238 seulement.
    → à la place, l'élève commet cette erreur : Cite aussi Np(235,93) ou Pu(235,94) (même nombre de masse).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__013`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__014`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__015`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__016`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__017`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Uranium 238 seulement.
    → à la place, l'élève commet cette erreur : Cite aussi Np(235,93) ou Pu(235,94) (même nombre de masse).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__002`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__003`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de Pu239 très petite devant l'âge de la Terre.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__004`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de U238 comparable à l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de Pu239 très petite devant l'âge de la Terre.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__005`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Dit que le plutonium n'est pas radioactif.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__006`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de U238 comparable à l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Dit que le plutonium n'est pas radioactif.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__007`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de U238 comparable à l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de Pu239 très petite devant l'âge de la Terre.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__008`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de Pu239 très petite devant l'âge de la Terre.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__009`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de U238 comparable à l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Ne compare pas les demi-vies à l'âge de la Terre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de Pu239 très petite devant l'âge de la Terre.
