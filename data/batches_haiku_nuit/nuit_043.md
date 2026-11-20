# Lot 043 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_043.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Étude d'un vernis à ongles
Contexte et données : Synthèse de l'éthanoate d'éthyle CH3COOC2H5 (acide éthanoïque + éthanol, acide sulfurique, chauffage à reflux). Étape 1 du mécanisme : flèche courbe d'un doublet non liant d'un oxygène vers H+. Protocole : V1 = 11,7 mL d'éthanol, V2 = 14,3 mL d'acide éthanoïque, 5 gouttes d'acide sulfurique, reflux 15 min (étape 1) ; ampoule à décanter avec 50 mL d'eau salée, élimination de la phase aqueuse (étape 2) ; lavage par l'hydrogénocarbonate de sodium, séchage, filtration (étape 3). Données (M en g/mol ; ρ en g/mL ; solubilité dans l'eau salée) : acide éthanoïque 60,0 ; 1,05 ; très grande — éthanol 46,1 ; 0,789 ; très grande — éthanoate d'éthyle 88,1 ; 0,902 ; presque nulle — acide sulfurique 98,0 ; très grande — eau salée ρ = 1,15. Couples CO2,H2O/HCO3− et CH3COOH/CH3COO−. Volume d'ester obtenu : 12,0 mL ; acide éthanoïque en excès. Propositions : A, éthanol en excès ; B, doubler l'acide sulfurique ; C, éliminer l'eau formée. Dosage du pigment Fe2O3 (optimum à 5 % en masse) : solution mère C0 = 3,58×10^−4 mol/L d'ions Fe2+ ; étalons de 50,0 mL avec Vi = 2,0 à 12,0 mL (S5 : 10,0 mL). Spectre d'absorption : maximum vers 510 nm. Courbe d'étalonnage A = f(C) : droite passant par l'origine ; A = 0,360 correspond à C = 32 µmol/L. Échantillon : m = 0,0103 g de vernis dans 50,0 mL ; Fe2O3 + 6H3O+ → 2Fe3+ + 9H2O ; chaque Fe3+ devient un Fe2+ ; As = 0,360 ; M(Fe2O3) = 159,7 g/mol.

### Fiche `etude-d-un-vernis-a-ongles__Q6__008`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation acido-basique correcte.
    → à la place, l'élève commet cette erreur : Fait réagir HCO3− comme un acide.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q6__009`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation acido-basique correcte.
    → à la place, l'élève commet cette erreur : Fait réagir HCO3− comme un acide.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q6__010`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation acido-basique correcte.
    → à la place, l'élève commet cette erreur : Fait réagir HCO3− comme un acide.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q6__011`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation acido-basique correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dioxyde de carbone.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `etude-d-un-vernis-a-ongles__Q6__012`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation acido-basique correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dioxyde de carbone.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `etude-d-un-vernis-a-ongles__Q6__013`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation acido-basique correcte.
    → à la place, l'élève commet cette erreur : Fait réagir HCO3− comme un acide.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dioxyde de carbone.
    → à la place, l'élève commet cette erreur : Dihydrogène.

### Fiche `etude-d-un-vernis-a-ongles__Q6__014`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation acido-basique correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q6__015`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation acido-basique correcte.
    → à la place, l'élève commet cette erreur : Fait réagir HCO3− comme un acide.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q6__016`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation acido-basique correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q6__017`
Question Q6 (0,5 pt) : Écrire l'équation de la réaction entre HCO3− et l'acide éthanoïque ; nommer le gaz formé.
Corrigé (pour toi seulement) : CH3COOH + HCO3− → CH3COO− + CO2,H2O ; gaz : dioxyde de carbone.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation acido-basique correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dioxyde de carbone.

### Fiche `etude-d-un-vernis-a-ongles__Q7__002`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nexp ≈ 0,123 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanol limitant : nmax = n(éthanol).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rendement = nexp/nmax.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__003`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
    → à la place, l'élève commet cette erreur : Utilise le volume comme une quantité de matière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nexp ≈ 0,123 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rendement = nexp/nmax.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 61 %.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `etude-d-un-vernis-a-ongles__Q7__004`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__005`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanol limitant : nmax = n(éthanol).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rendement = nexp/nmax.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__006`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanol limitant : nmax = n(éthanol).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nmax ≈ 0,200 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Rapport inversé.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 61 %.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `etude-d-un-vernis-a-ongles__Q7__007`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__008`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Prend l'acide éthanoïque comme limitant.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Rapport inversé.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 61 %.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `etude-d-un-vernis-a-ongles__Q7__009`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
    → à la place, l'élève commet cette erreur : Utilise le volume comme une quantité de matière.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanol limitant : nmax = n(éthanol).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nmax ≈ 0,200 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Rapport inversé.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 61 %.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `etude-d-un-vernis-a-ongles__Q7__010`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nexp ≈ 0,123 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Prend l'acide éthanoïque comme limitant.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 61 %.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `etude-d-un-vernis-a-ongles__Q7__011`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
    → à la place, l'élève commet cette erreur : Utilise le volume comme une quantité de matière.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanol limitant : nmax = n(éthanol).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Rapport inversé.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__012`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Prend l'acide éthanoïque comme limitant.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nmax ≈ 0,200 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Rapport inversé.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__013`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nmax ≈ 0,200 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__014`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
    → à la place, l'élève commet cette erreur : Utilise le volume comme une quantité de matière.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Prend l'acide éthanoïque comme limitant.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Rapport inversé.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__015`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M.
    → à la place, l'élève commet cette erreur : Utilise le volume comme une quantité de matière.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Prend l'acide éthanoïque comme limitant.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : nmax ≈ 0,200 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 61 %.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `etude-d-un-vernis-a-ongles__Q7__016`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rendement = nexp/nmax.
    → à la place, l'élève commet cette erreur : Rapport inversé.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q7__017`
Question Q7 (1,5 pt) : Déterminer le rendement de la synthèse (12,0 mL d'ester, acide éthanoïque en excès). (Résolution de problème.)
Corrigé (pour toi seulement) : nexp = ρ·V/M = 0,902×12,0/88,1 ≈ 0,123 mol. Éthanol limitant : nmax = 0,789×11,7/46,1 ≈ 0,200 mol. Rendement ≈ 0,123/0,200 ≈ 61 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nexp ≈ 0,123 mol.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Éthanol limitant : nmax = n(éthanol).
    → à la place, l'élève commet cette erreur : Prend l'acide éthanoïque comme limitant.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : nmax ≈ 0,200 mol.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rendement = nexp/nmax.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 61 %.

### Fiche `etude-d-un-vernis-a-ongles__Q8__002`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A justifiée (excès de réactif).
    → à la place, l'élève commet cette erreur : Choisit sans justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
    → à la place, l'élève commet cette erreur : Choisit B.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q8__003`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A justifiée (excès de réactif).
    → à la place, l'élève commet cette erreur : Choisit sans justifier.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B rejetée (catalyseur sans effet sur le rendement).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-un-vernis-a-ongles__Q8__004`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A justifiée (excès de réactif).
    → à la place, l'élève commet cette erreur : Choisit sans justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
    → à la place, l'élève commet cette erreur : Choisit B.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `etude-d-un-vernis-a-ongles__Q8__005`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A justifiée (excès de réactif).
    → à la place, l'élève commet cette erreur : Choisit sans justifier.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B rejetée (catalyseur sans effet sur le rendement).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `etude-d-un-vernis-a-ongles__Q8__006`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A justifiée (excès de réactif).
    → à la place, l'élève commet cette erreur : Choisit sans justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
    → à la place, l'élève commet cette erreur : Choisit B.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q8__007`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A justifiée (excès de réactif).
    → à la place, l'élève commet cette erreur : Choisit sans justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-un-vernis-a-ongles__Q8__008`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A justifiée (excès de réactif).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q8__009`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B rejetée (catalyseur sans effet sur le rendement).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `etude-d-un-vernis-a-ongles__Q8__010`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B rejetée (catalyseur sans effet sur le rendement).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C discutée (élimination d'un produit, montage nécessaire).

### Fiche `etude-d-un-vernis-a-ongles__Q8__011`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
    → à la place, l'élève commet cette erreur : Choisit B.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C discutée (élimination d'un produit, montage nécessaire).

### Fiche `etude-d-un-vernis-a-ongles__Q8__012`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A justifiée (excès de réactif).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).

### Fiche `etude-d-un-vernis-a-ongles__Q8__013`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C discutée (élimination d'un produit, montage nécessaire).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `etude-d-un-vernis-a-ongles__Q8__014`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B rejetée (catalyseur sans effet sur le rendement).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C discutée (élimination d'un produit, montage nécessaire).

### Fiche `etude-d-un-vernis-a-ongles__Q8__015`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C discutée (élimination d'un produit, montage nécessaire).

### Fiche `etude-d-un-vernis-a-ongles__Q8__016`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B rejetée (catalyseur sans effet sur le rendement).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C discutée (élimination d'un produit, montage nécessaire).

### Fiche `etude-d-un-vernis-a-ongles__Q8__017`
Question Q8 (0,75 pt) : Choisir la ou les propositions (A, B, C) permettant d'augmenter le rendement. Justifier.
Corrigé (pour toi seulement) : A : mettre un réactif en excès déplace l'équilibre (accepté). B : faux, le catalyseur ne modifie pas l'état final. C : en principe juste, mais le chauffage à reflux ne retire pas l'eau ; il faudrait un montage Dean-Stark.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A justifiée (excès de réactif).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B rejetée (catalyseur sans effet sur le rendement).
    → à la place, l'élève commet cette erreur : Choisit B.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C discutée (élimination d'un produit, montage nécessaire).

### Fiche `etude-d-un-vernis-a-ongles__Q9__002`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__003`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__004`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C5 = C0·V0/V5.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__005`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__006`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__007`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__008`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C5 = C0·V0/V5.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.

### Fiche `etude-d-un-vernis-a-ongles__Q9__009`
Question Q9 (0,75 pt) : Indiquer la verrerie pour préparer S5 (10,0 mL de S0 complétés à 50,0 mL) et calculer C5.
Corrigé (pour toi seulement) : Pipette jaugée de 10,0 mL (ou burette), fiole jaugée de 50,0 mL. C5 = C0·V0/V5 = 3,58×10^−4×10,0/50,0 ≈ 7,16×10^−5 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C5 = C0·V0/V5.
    → à la place, l'élève commet cette erreur : C5 = C0·V5/V0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,16×10^−5 mol/L.
