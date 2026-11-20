# Lot 032 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_032.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `des-batteries-a-flux-redox-organiques__Q7__002`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__003`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__004`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,4×10^3 L.
    → à la place, l'élève commet cette erreur : Oublie la multiplication par 60.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__005`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__006`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,4×10^3 L.
    → à la place, l'élève commet cette erreur : Oublie la multiplication par 60.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__007`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__008`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__009`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__010`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,4×10^3 L.
    → à la place, l'élève commet cette erreur : Oublie la multiplication par 60.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__011`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__012`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__013`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,4×10^3 L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `des-batteries-a-flux-redox-organiques__Q7__014`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__015`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,4×10^3 L.
    → à la place, l'élève commet cette erreur : Oublie la multiplication par 60.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__016`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__017`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,4×10^3 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q8__002`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__003`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__004`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Doubler la quantité de matière des électrolytes (volume ou concentration).
    → à la place, l'élève commet cette erreur : Propose de doubler le nombre de cellules (la puissance change).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__005`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__006`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__007`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__008`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__009`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__010`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__011`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__012`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Doubler la quantité de matière des électrolytes (volume ou concentration).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `des-batteries-a-flux-redox-organiques__Q8__013`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__014`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__015`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Doubler la quantité de matière des électrolytes (volume ou concentration).
    → à la place, l'élève commet cette erreur : Propose de doubler le nombre de cellules (la puissance change).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__016`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Doubler la quantité de matière des électrolytes (volume ou concentration).
    → à la place, l'élève commet cette erreur : Propose de doubler le nombre de cellules (la puissance change).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__017`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__002`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = 1,5×10^4 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = 9,0×10^4 Wh (Δt en h).
    → à la place, l'élève commet cette erreur : Δt en secondes avec une unité Wh.

### Fiche `des-batteries-a-flux-redox-organiques__Q9__003`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = 1,5×10^4 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = 9,0×10^4 Wh (Δt en h).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__004`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = 1,5×10^4 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = 9,0×10^4 Wh (Δt en h).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__005`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = 1,5×10^4 W.
    → à la place, l'élève commet cette erreur : Utilise U = 1 V.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = 9,0×10^4 Wh (Δt en h).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__006`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = 1,5×10^4 W.
    → à la place, l'élève commet cette erreur : Utilise U = 1 V.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = 9,0×10^4 Wh (Δt en h).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__007`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = 1,5×10^4 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = 9,0×10^4 Wh (Δt en h).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__008`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = 1,5×10^4 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = 9,0×10^4 Wh (Δt en h).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__009`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = 1,5×10^4 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = 9,0×10^4 Wh (Δt en h).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__010`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = 1,5×10^4 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = 9,0×10^4 Wh (Δt en h).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__011`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = 1,5×10^4 W.
    → à la place, l'élève commet cette erreur : Utilise U = 1 V.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = 9,0×10^4 Wh (Δt en h).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__012`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = 1,5×10^4 W.
    → à la place, l'élève commet cette erreur : Utilise U = 1 V.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = 9,0×10^4 Wh (Δt en h).
    → à la place, l'élève commet cette erreur : Δt en secondes avec une unité Wh.

### Fiche `des-batteries-a-flux-redox-organiques__Q9__013`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = 1,5×10^4 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = 9,0×10^4 Wh (Δt en h).
    → à la place, l'élève commet cette erreur : Δt en secondes avec une unité Wh.

### Fiche `des-batteries-a-flux-redox-organiques__Q9__014`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = 1,5×10^4 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = 9,0×10^4 Wh (Δt en h).
    → à la place, l'élève commet cette erreur : Δt en secondes avec une unité Wh.

### Fiche `des-batteries-a-flux-redox-organiques__Q9__015`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = 1,5×10^4 W.
    → à la place, l'élève commet cette erreur : Utilise U = 1 V.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = 9,0×10^4 Wh (Δt en h).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__016`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = 1,5×10^4 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = 9,0×10^4 Wh (Δt en h).
    → à la place, l'élève commet cette erreur : Δt en secondes avec une unité Wh.

### Fiche `des-batteries-a-flux-redox-organiques__Q9__017`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = 1,5×10^4 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = 9,0×10^4 Wh (Δt en h).

---
## Exercice : Des écoulements sanguins
Contexte et données : Bernoulli sur une ligne de courant : PA + ρ·g·zA + ½ρvA² = PB + ρ·g·zB + ½ρvB². 1 mmHg = différence de pression entre deux points d'une colonne de mercure immobile séparés de 1 mm. En statique, vA = vB = 0. ρsang = 1,05×10^3 kg/m³ ; ρHg = 13,6×10^3 kg/m³ ; g = 9,81 N/kg. Valve aortique modélisée par des cylindres de diamètres dA et dB, écoulement horizontal. Rétrécissement serré si : vitesse maximale > 4 m/s en sortie de valve ; différence de pression > 50 mmHg ; section en B < 1 cm². Patient : vA = 1,0 m/s, vB = 4,2 m/s, dA = 20,2 mm. Partie B, loi de Poiseuille : |ΔP| = R·Dv avec R = 64·η·L/(π·d^4) selon l'énoncé (R inversement proportionnelle à d^4). P1 (artère) = 16,0×10^3 Pa ; P2 (veine) = 1,3×10^3 Pa ; résistance d'un capillaire R = 1,0×10^16 SI ; débit dans l'artère 5×10^−6 m³/s ; le texte parle d'un réseau de plusieurs millions de capillaires ; sur la figure 3, le diamètre d'un capillaire est très inférieur à celui d'une artère ou d'une veine.

### Fiche `des-ecoulements-sanguins__Q1__002`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli avec vA = vB = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔP = ρHg·g·Δz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__003`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.
    → à la place, l'élève commet cette erreur : Oublie la conversion mm → m.
