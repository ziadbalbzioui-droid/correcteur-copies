# Lot 02 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_02.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `coloration-de-la-laine__Q5__000`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quantités initiales ≈ 5,0×10^−3 mol chacune.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactif limitant ou proportions stœchiométriques.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mmax ≈ 1,6 g.

### Fiche `coloration-de-la-laine__Q5__001`
Question Q5 (0,75 pt) : Déterminer, en justifiant, la masse maximale de colorant.
Corrigé (pour toi seulement) : n(acide sulfanilique) = 0,87/173,2 ≈ 5,0×10^−3 mol ; n(β-naphtol) = 0,72/144,2 ≈ 5,0×10^−3 mol : proportions stœchiométriques. mmax = 5,0×10^−3×328,3 ≈ 1,6 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quantités initiales ≈ 5,0×10^−3 mol chacune.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactif limitant ou proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Prend HNO2 comme réactif limitant.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mmax ≈ 1,6 g.
    → à la place, l'élève commet cette erreur : Additionne les masses des réactifs (1,59 g) sans raisonnement molaire.

### Fiche `coloration-de-la-laine__Q6__000`
Question Q6 (0,5 pt) : Déterminer le rendement de la synthèse.
Corrigé (pour toi seulement) : ρ = 1,53/1,64 ≈ 0,93 = 93 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρ = mexp/mmax.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 93 %.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `coloration-de-la-laine__Q6__001`
Question Q6 (0,5 pt) : Déterminer le rendement de la synthèse.
Corrigé (pour toi seulement) : ρ = 1,53/1,64 ≈ 0,93 = 93 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρ = mexp/mmax.
    → à la place, l'élève commet cette erreur : Rapport inversé (107 %).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 93 %.

### Fiche `coloration-de-la-laine__Q7__000`
Question Q7 (0,5 pt) : Déterminer la couleur du colorant à l'aide de son spectre.
Corrigé (pour toi seulement) : Maximum d'absorption vers 480 nm (bleu) ; la couleur perçue est la complémentaire : orange.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Maximum d'absorption vers 480 nm (bleu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur complémentaire : orange.

### Fiche `coloration-de-la-laine__Q7__001`
Question Q7 (0,5 pt) : Déterminer la couleur du colorant à l'aide de son spectre.
Corrigé (pour toi seulement) : Maximum d'absorption vers 480 nm (bleu) ; la couleur perçue est la complémentaire : orange.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Maximum d'absorption vers 480 nm (bleu).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur complémentaire : orange.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `coloration-de-la-laine__Q8__000`
Question Q8 (0,5 pt) : Démontrer comment obtenir C pour le titrage n°1 à partir de VE1 = 13,50 mL.
Corrigé (pour toi seulement) : Équivalence : Cdiluée·VA = CB·VE ; dilution 10 fois : C = 10·CB·VE/VA = 10×0,10×13,50/10,0 = 1,35 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (stœchiométrie 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 et C ≈ 1,35 mol/L.

### Fiche `coloration-de-la-laine__Q8__001`
Question Q8 (0,5 pt) : Démontrer comment obtenir C pour le titrage n°1 à partir de VE1 = 13,50 mL.
Corrigé (pour toi seulement) : Équivalence : Cdiluée·VA = CB·VE ; dilution 10 fois : C = 10·CB·VE/VA = 10×0,10×13,50/10,0 = 1,35 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (stœchiométrie 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 et C ≈ 1,35 mol/L.

### Fiche `coloration-de-la-laine__Q9__001`
Question Q9 (0,25 pt) : Choisir la moyenne Cmoy et l'écart-type σ parmi les valeurs proposées.
Corrigé (pour toi seulement) : Cmoy = 1,3621 mol/L ; σ = 0,009 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1,3621 et 0,009.

---
## Exercice : Combustible MOX pour limiter les déchets nucléaires
Contexte et données : Âge de la Terre : 4,5 milliards d'années ; M(Pu239) = 239 g/mol ; NA = 6,02×10^23 mol^−1. Demi-vies : U(238,92) 4,5×10^9 ans ; U(235,92) 7,04×10^8 ans ; Pu(239,94) 24 110 ans ; Np(235,93) 396 jours ; Ba(140,56) 12,8 jours ; Pu(235,94) 25 min ; Kr(93,36) 1,3 s. Fission : U(235,92) + n → Kr(93,36) + Ba(140,56) + 3n. U238 capture un neutron pour donner U239, qui subit deux désintégrations β− successives jusqu'à Pu239 (passage par le neptunium Np, Z = 93). Pu(239,94) → U(235,92) + He(4,2). N(t) = N0·e^(−λt). A = λ·N (Bq). Classification des déchets : vie longue si demi-vie > 31 ans ; haute activité HA si > 10^6 Bq/g ; pour HA et vie longue : pas encore de filière opérationnelle (stockage profond à l'étude).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__000`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 92 protons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 143 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q1__001`
Question Q1 (0,5 pt) : Donner la composition du noyau d'uranium 235.
Corrigé (pour toi seulement) : 92 protons et 235 − 92 = 143 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 92 protons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 143 neutrons.
    → à la place, l'élève commet cette erreur : Annonce 235 neutrons.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__000`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q2__001`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le ou les noyaux radioactifs isotopes de l'uranium 235 dans le tableau.
Corrigé (pour toi seulement) : Isotopes : même nombre de protons, nombre de neutrons différent. Seul l'uranium 238 (Z = 92) convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Uranium 238 seulement.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__000`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de U238 comparable à l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Ne compare pas les demi-vies à l'âge de la Terre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie de Pu239 très petite devant l'âge de la Terre.
    → à la place, l'élève commet cette erreur : Dit que le plutonium n'est pas radioactif.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q3__001`
Question Q3 (0,5 pt) : Expliquer pourquoi l'uranium 238 est toujours présent depuis l'origine de la Terre, contrairement au plutonium 239.
Corrigé (pour toi seulement) : La demi-vie de U238 (4,5×10^9 ans) est égale à l'âge de la Terre : il en reste environ la moitié. Celle du Pu239 (24 110 ans) est négligeable devant l'âge de la Terre : il n'en reste quasiment plus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de U238 comparable à l'âge de la Terre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie de Pu239 très petite devant l'âge de la Terre.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__000`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3 neutrons produits pour 1 consommé.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.
    → à la place, l'élève commet cette erreur : Dit que les noyaux de krypton et de baryum se fissionnent à leur tour.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q4__001`
Question Q4 (0,5 pt) : Expliquer en quoi cette fission peut être qualifiée de réaction en chaîne.
Corrigé (pour toi seulement) : Chaque fission libère 3 neutrons qui peuvent provoquer à leur tour d'autres fissions, libérant d'autres neutrons…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3 neutrons produits pour 1 consommé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ces neutrons provoquent d'autres fissions.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__000`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capture : U238 + n → U239.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : U239 → Np239 + e(0,−1).
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Np239 → Pu239 + e(0,−1).
    → à la place, l'élève commet cette erreur : Nombre de masse qui change lors de la désintégration β−.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Particule émise : électron.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q5__001`
Question Q5 (1 pt) : Écrire les trois équations permettant de passer de U238 à Pu239 et nommer la particule émise lors d'une désintégration β−.
Corrigé (pour toi seulement) : U(238,92) + n(1,0) → U(239,92) ; U(239,92) → Np(239,93) + e(0,−1) ; Np(239,93) → Pu(239,94) + e(0,−1). Particule émise : électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capture : U238 + n → U239.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : U239 → Np239 + e(0,−1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Np239 → Pu239 + e(0,−1).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Répond « neutron ».

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q6__001`
Question Q6 (0,25 pt) : Indiquer le type de radioactivité de Pu(239,94) → U(235,92) + He(4,2).
Corrigé (pour toi seulement) : Émission d'un noyau d'hélium : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__000`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2 injecté dans la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q7__001`
Question Q7 (0,75 pt) : Établir λ en fonction de t1/2 et en déduire que λ(Pu239) = 9,1×10^−13 s^−1.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ = ln2/t1/2. λ = ln2/(24 110×365×24×3600) ≈ 9,1×10^−13 s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2 injecté dans la loi.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : λ = t1/2/ln2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion de t1/2 en s et valeur 9,1×10^−13 s^−1.
    → à la place, l'élève commet cette erreur : Garde t1/2 en années (λ ≈ 2,9×10^−5).

### Fiche `combustible-mox-pour-limiter-les-dechets-radioactifs__Q8__000`
Question Q8 (1 pt) : Montrer, avec le tableau 2, l'intérêt du MOX en analysant la gestion actuelle des déchets de la catégorie du plutonium 239. (Résolution de problème.)
Corrigé (pour toi seulement) : Demi-vie 24 110 ans > 31 ans : vie longue. Activité massique : A = λ·N avec N = (m/M)·NA pour 1 g : A = 9,1×10^−13×6,02×10^23/239 ≈ 2,3×10^9 Bq/g > 10^6 : haute activité. Pas de filière opérationnelle : recycler le plutonium dans le MOX réduit ces déchets.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vie longue (24 110 ans > 31 ans).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = λ·NA·m/M pour 1 g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 2,3×10^9 Bq/g : haute activité.
    → à la place, l'élève commet cette erreur : Classe le plutonium en faible activité.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de filière opérationnelle : intérêt du recyclage en MOX.

---
## Exercice : Contrôle d'un médicament (ibuprofène)
Contexte et données : Boîte d'ibuprofène étiquetée 200 mg. L'ibuprofène possède un groupe carboxyle (acide carboxylique), noté R–COOH. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; C=O acide carboxylique 1 680–1 710 cm^−1 (forte). Le spectre de l'échantillon montre une bande large autour de 3 000 cm^−1 et une bande forte et fine vers 1 700 cm^−1. Protocole : l'ibuprofène d'un comprimé est mis dans une fiole de 100 mL ; on en prélève 20 mL, on ajoute 50 mL d'eau et 5 gouttes de rouge de crésol ; titrage par la soude Cb = 2,5×10^−2 mol/L. M(ibuprofène) = 206,28 g/mol ; pKA = 4,91 ; pH à l'équivalence ≈ 8,1 ; zone de virage du rouge de crésol : 7,2–8,8 ; virage à Vb,eq = 15,5 mL. L'ibuprofène est commercialisé en 100, 200 ou 400 mg.

### Fiche `controle-d-un-medicament__Q2__000`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle.
    → à la place, l'élève commet cette erreur : Nomme le groupe « hydroxyle ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des acides carboxyliques.
    → à la place, l'élève commet cette erreur : Famille des alcools ou des cétones.

### Fiche `controle-d-un-medicament__Q2__001`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle.
    → à la place, l'élève commet cette erreur : Nomme le groupe « hydroxyle ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des acides carboxyliques.
    → à la place, l'élève commet cette erreur : Famille des alcools ou des cétones.

### Fiche `controle-d-un-medicament__Q3__000`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__001`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q5__000`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits R–COO− et H2O.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `controle-d-un-medicament__Q5__001`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs R–COOH et HO−.
    → à la place, l'élève commet cette erreur : Fait réagir H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits R–COO− et H2O.
    → à la place, l'élève commet cette erreur : Produit R–COOH2+.

### Fiche `controle-d-un-medicament__Q6__001`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le virage repère l'équivalence.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `controle-d-un-medicament__Q7__000`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHéq dans la zone de virage.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur adapté (avec éventuelle nuance).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `controle-d-un-medicament__Q7__001`
Question Q7 (0,5 pt) : Discuter le choix de cet indicateur coloré (pH à l'équivalence ≈ 8,1 ; zone de virage 7,2–8,8).
Corrigé (pour toi seulement) : Le pH à l'équivalence (8,1) est compris dans la zone de virage (7,2–8,8) : indicateur adapté. Un suivi pH-métrique serait cependant plus précis.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHéq dans la zone de virage.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur adapté (avec éventuelle nuance).

### Fiche `controle-d-un-medicament__Q8__001`
Question Q8 (1 pt) : Déterminer la masse d'ibuprofène contenue dans le comprimé (Vb,eq = 15,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : n(RCOOH) dans 20 mL = Cb·Vb,eq = 2,5×10^−2×15,5×10^−3 ≈ 3,9×10^−4 mol. Dans 100 mL : ×5 ⇒ 1,94×10^−3 mol. m = n·M = 1,94×10^−3×206,28 ≈ 0,40 g = 400 mg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(RCOOH) = Cb·Vb,eq.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,9×10^−4 mol dans 20 mL.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 5 (20 mL prélevés sur 100 mL).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 400 mg.

### Fiche `controle-d-un-medicament__Q9__000`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 400 mg correspond à une forme commercialisée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

### Fiche `controle-d-un-medicament__Q9__001`
Question Q9 (0,5 pt) : Justifier que la valeur obtenue est compatible avec une erreur d'étiquetage.
Corrigé (pour toi seulement) : On trouve environ 400 mg, ce qui correspond à la forme commercialisée de 400 mg et non aux 200 mg annoncés : erreur d'étiquetage.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 400 mg correspond à une forme commercialisée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Différent des 200 mg annoncés : erreur d'étiquetage.

---
## Exercice : Datation d'une roche du site de Meymac
Contexte et données : Datation au strontium 87 issu de la désintégration du rubidium 87. Données : t1/2(Rb87) = 49,2×10^9 a ; λ = 1,41×10^−11 a^−1 ; datation d'un échantillon de 1 g possible tant qu'il reste au moins Nmin = 2,0×10^9 noyaux de Rb87. Extrait du diagramme (N,Z) : la flèche part de Rb(87,37) vers Sr(87,38). Échantillon de 1 g contenant à sa formation NRb(0) = 5,8×10^20 noyaux ; le rapport 5,8×10^20 / 2,0×10^9 est compris entre 2^38 et 2^39. Le site a plusieurs centaines de millions d'années. Équation différentielle : dNRb/dt = −λ·NRb. Équation 1 : NSr(t) = NSr(0) + NSr formé(t). Équation 3 : y = b + (e^(λt) − 1)·x. Modélisation des mesures (figure 1) : y = 0,7105 + 0,0042·x.

### Fiche `datation-d-une-roche__Q10__000`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NSr formé(t) = NRb(0) − NRb(t).
    → à la place, l'élève commet cette erreur : NSr formé = NRb(t) − NRb(0) (signe inversé).

### Fiche `datation-d-une-roche__Q10__001`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : chaque Rb désintégré donne un Sr.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q11__000`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `datation-d-une-roche__Q11__001`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et factorisation aboutissant à l'égalité.

### Fiche `datation-d-une-roche__Q12__000`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Identifie 0,7105 à e^(λt) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = ln(1,0042)/λ.
    → à la place, l'élève commet cette erreur : t = ln(0,0042)/λ (oubli du +1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 3,0×10^8 a avec unité.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `datation-d-une-roche__Q12__001`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Identifie 0,7105 à e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 3,0×10^8 a avec unité.
    → à la place, l'élève commet cette erreur : Résultat sans unité ou en secondes sans conversion.

### Fiche `datation-d-une-roche__Q1__000`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__001`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q2__000`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).

### Fiche `datation-d-une-roche__Q2__001`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).

### Fiche `datation-d-une-roche__Q3__000`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation-d-une-roche__Q3__001`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Répond « fission ».

### Fiche `datation-d-une-roche__Q4__000`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__001`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q5__000`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation N(n·t1/2) = N0/2^n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n max = 38 (et non 39), justifié par l'encadrement.
