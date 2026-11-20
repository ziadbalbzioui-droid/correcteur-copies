# Lot 038 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_038.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Étude d'un herbicide
Contexte et données : Acide pélargonique = acide nonanoïque C8H17COOH (9 carbones, groupe carboxyle). Concentration en masse indiquée par le fabricant : 43,06 g/L ; M = 158 g/mol ; u(cm) = 1,2 g/L ; compatibilité si |x − xref|/u(x) ≤ 2. Matériel : fioles jaugées de 50,0 / 100,0 / 200,0 mL ; pipettes jaugées de 2,0 / 5,0 / 10,0 / 20,0 mL ; éprouvettes ; soude C = 1,00×10^−2 mol/L. Solution S = herbicide dilué 10 fois ; VS = 5,0 mL titrés. Courbe pH-métrique : la méthode des tangentes (ou le maximum de la dérivée) donne VE = 14,4 mL et pH à l'équivalence ≈ 8,6. Indicateurs : hélianthine 3,2–4,4 (rouge/jaune) ; BBT 6,0–7,6 (jaune/bleu) ; indicateur TA 8,2–9,8 (incolore/rose).

### Fiche `etude-d-un-herbicide__Q2__014`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée et fiole jaugée adaptées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__015`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée adaptées.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette pour prélever.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__016`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 : Vfiole = 10·Vpipette.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée adaptées.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette pour prélever.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q2__017`
Question Q2 (0,75 pt) : Proposer un protocole pour diluer la solution d'un facteur 10 avec le matériel disponible.
Corrigé (pour toi seulement) : Vfille = 10·Vmère : prélever 20,0 mL (ou 10,0 / 5,0 mL) à la pipette jaugée, verser dans une fiole jaugée de 200,0 mL (ou 100,0 / 50,0 mL), compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 : Vfiole = 10·Vpipette.
    → à la place, l'élève commet cette erreur : Pipette de 10 mL et fiole de 200 mL (facteur 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée et fiole jaugée adaptées.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette pour prélever.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge et homogénéiser.

### Fiche `etude-d-un-herbicide__Q3__002`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__003`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `etude-d-un-herbicide__Q3__004`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__005`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__006`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__007`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__008`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `etude-d-un-herbicide__Q3__009`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__010`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__011`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « pH = 7 ».

### Fiche `etude-d-un-herbicide__Q3__012`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__013`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__014`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `etude-d-un-herbicide__Q3__015`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__016`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportions stœchiométriques.

### Fiche `etude-d-un-herbicide__Q3__017`
Question Q3 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Réactifs introduits dans les proportions stœchiométriques ; changement de réactif limitant.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « pH = 7 ».

### Fiche `etude-d-un-herbicide__Q4__002`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Aucune démarche.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__003`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 14,4 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `etude-d-un-herbicide__Q4__004`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__005`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__006`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Aucune démarche.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 14,4 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `etude-d-un-herbicide__Q4__007`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 14,4 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `etude-d-un-herbicide__Q4__008`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__009`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__010`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__011`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 14,4 mL.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `etude-d-un-herbicide__Q4__012`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 14,4 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `etude-d-un-herbicide__Q4__013`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 14,4 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `etude-d-un-herbicide__Q4__014`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__015`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__016`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : Aucune démarche.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 14,4 mL.

### Fiche `etude-d-un-herbicide__Q4__017`
Question Q4 (0,5 pt) : Déterminer VE en explicitant la démarche.
Corrigé (pour toi seulement) : Méthode des tangentes (ou abscisse du maximum de dpH/dV) : VE ≈ 14,4 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 14,4 mL.
    → à la place, l'élève commet cette erreur : Lit le volume à pH = 7.

### Fiche `etude-d-un-herbicide__Q5__002`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `etude-d-un-herbicide__Q5__003`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Inverse VS et VE.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CapS ≈ 2,9×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `etude-d-un-herbicide__Q5__004`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Inverse VS et VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `etude-d-un-herbicide__Q5__005`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Inverse VS et VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `etude-d-un-herbicide__Q5__006`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Inverse VS et VE.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CapS ≈ 2,9×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `etude-d-un-herbicide__Q5__007`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CapS ≈ 2,9×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `etude-d-un-herbicide__Q5__008`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `etude-d-un-herbicide__Q5__009`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.

### Fiche `etude-d-un-herbicide__Q5__010`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CapS ≈ 2,9×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.

### Fiche `etude-d-un-herbicide__Q5__011`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CapS ≈ 2,9×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-un-herbicide__Q5__012`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `etude-d-un-herbicide__Q5__013`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Inverse VS et VE.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CapS ≈ 2,9×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `etude-d-un-herbicide__Q5__014`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.

### Fiche `etude-d-un-herbicide__Q5__015`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Inverse VS et VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.
