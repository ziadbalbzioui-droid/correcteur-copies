# Lot 031 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_031.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Des batteries à flux redox organiques
Contexte et données : Batterie à flux : deux réservoirs d'électrolytes, une cellule électrochimique et une membrane laissant passer les ions H+. Couples BQDS/H2BQDS et AQS/H2AQS. Décharge : BQDS + H2AQS → H2BQDS + AQS. Figure 1 : l'électrolyte 1 est du côté de l'électrode positive, l'électrolyte 2 du côté de l'électrode négative. Cellule : 250 A pendant 6,0 h ; concentrations apportées en BQDS et H2AQS : 1,0 mol/L ; seuls 70 % des électrons contribuent au courant. NA = 6,02×10^23 ; e = 1,6×10^−19 C ; F = 96 500 C/mol. Système de 60 cellules en série : Usystème = 60 V, I = 250 A. Seuil du marché : énergie volumique d'au moins 10 Wh/L (énergie / volume total d'électrolytes).

### Fiche `des-batteries-a-flux-redox-organiques__Q3__016`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction (consommation d'électrons) à la borne positive.
    → à la place, l'élève commet cette erreur : Associe oxydation et borne positive.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS = électrolyte 1.
    → à la place, l'élève commet cette erreur : Répond électrolyte 2.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__017`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction (consommation d'électrons) à la borne positive.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__002`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__003`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__004`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'électrolyte 2 vers l'électrolyte 1.
    → à la place, l'élève commet cette erreur : Sens inverse.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__005`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__006`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'électrolyte 2 vers l'électrolyte 1.
    → à la place, l'élève commet cette erreur : Sens inverse.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__007`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'électrolyte 2 vers l'électrolyte 1.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__008`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'électrolyte 2 vers l'électrolyte 1.
    → à la place, l'élève commet cette erreur : Sens inverse.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__009`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'électrolyte 2 vers l'électrolyte 1.
    → à la place, l'élève commet cette erreur : Sens inverse.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__010`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'électrolyte 2 vers l'électrolyte 1.
    → à la place, l'élève commet cette erreur : Sens inverse.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__011`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__012`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'électrolyte 2 vers l'électrolyte 1.
    → à la place, l'élève commet cette erreur : Sens inverse.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__013`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__014`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__015`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H+ produits côté négatif et consommés côté positif.
    → à la place, l'élève commet cette erreur : Dit que les H+ suivent les électrons dans le circuit.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__016`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__017`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H+ produits côté négatif et consommés côté positif.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__002`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__003`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__004`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__005`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__006`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt avec Δt en s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__007`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__008`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__009`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt avec Δt en s.
    → à la place, l'élève commet cette erreur : Δt en heures (1 500 C).

### Fiche `des-batteries-a-flux-redox-organiques__Q5__010`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__011`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__012`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__013`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__014`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__015`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt avec Δt en s.
    → à la place, l'élève commet cette erreur : Δt en heures (1 500 C).

### Fiche `des-batteries-a-flux-redox-organiques__Q5__016`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt avec Δt en s.
    → à la place, l'élève commet cette erreur : Δt en heures (1 500 C).

### Fiche `des-batteries-a-flux-redox-organiques__Q5__017`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt avec Δt en s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__002`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 2 : n(BQDS) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (56 L).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vréel = Vth/0,70 ≈ 40 L.
    → à la place, l'élève commet cette erreur : Multiplie par 0,70 (20 L).

### Fiche `des-batteries-a-flux-redox-organiques__Q6__003`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vth ≈ 28 L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__004`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 2 : n(BQDS) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (56 L).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__005`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__006`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__007`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 2 : n(BQDS) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (56 L).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vth ≈ 28 L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__008`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__009`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 2 : n(BQDS) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (56 L).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__010`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 2 : n(BQDS) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (56 L).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__011`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vréel = Vth/0,70 ≈ 40 L.
    → à la place, l'élève commet cette erreur : Multiplie par 0,70 (20 L).

### Fiche `des-batteries-a-flux-redox-organiques__Q6__012`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 2 : n(BQDS) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (56 L).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vth ≈ 28 L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vréel = Vth/0,70 ≈ 40 L.
    → à la place, l'élève commet cette erreur : Multiplie par 0,70 (20 L).

### Fiche `des-batteries-a-flux-redox-organiques__Q6__013`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__014`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vth ≈ 28 L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__015`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vth ≈ 28 L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__016`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vréel = Vth/0,70 ≈ 40 L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__017`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 2 : n(BQDS) = n(e−)/2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (56 L).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vth ≈ 28 L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vréel = Vth/0,70 ≈ 40 L.
    → à la place, l'élève commet cette erreur : Multiplie par 0,70 (20 L).
