# Lot 030 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_030.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `des-batteries-a-flux-redox-organiques__Q10__014`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : > 10 Wh/L : oui.
    → à la place, l'élève commet cette erreur : Pas de comparaison au seuil.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__015`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__016`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__017`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : EV ≈ 19 Wh/L (volume total des deux électrolytes).
    → à la place, l'élève commet cette erreur : Divise par un seul volume (38 Wh/L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : > 10 Wh/L : oui.
    → à la place, l'élève commet cette erreur : Pas de comparaison au seuil.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__002`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS + 2H+ + 2e− = H2BQDS.
    → à la place, l'élève commet cette erreur : Oublie les H+.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AQS + 2H+ + 2e− = H2AQS.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__003`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AQS + 2H+ + 2e− = H2AQS.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__004`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AQS + 2H+ + 2e− = H2AQS.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__005`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS + 2H+ + 2e− = H2BQDS.
    → à la place, l'élève commet cette erreur : Oublie les H+.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AQS + 2H+ + 2e− = H2AQS.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__006`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AQS + 2H+ + 2e− = H2AQS.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__007`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS + 2H+ + 2e− = H2BQDS.
    → à la place, l'élève commet cette erreur : Oublie les H+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AQS + 2H+ + 2e− = H2AQS.
    → à la place, l'élève commet cette erreur : Un seul électron.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__008`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AQS + 2H+ + 2e− = H2AQS.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__009`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AQS + 2H+ + 2e− = H2AQS.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__010`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AQS + 2H+ + 2e− = H2AQS.
    → à la place, l'élève commet cette erreur : Un seul électron.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__011`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AQS + 2H+ + 2e− = H2AQS.
    → à la place, l'élève commet cette erreur : Un seul électron.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__012`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AQS + 2H+ + 2e− = H2AQS.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__013`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS + 2H+ + 2e− = H2BQDS.
    → à la place, l'élève commet cette erreur : Oublie les H+.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AQS + 2H+ + 2e− = H2AQS.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__014`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS + 2H+ + 2e− = H2BQDS.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AQS + 2H+ + 2e− = H2AQS.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `des-batteries-a-flux-redox-organiques__Q1__015`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS + 2H+ + 2e− = H2BQDS.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AQS + 2H+ + 2e− = H2AQS.
    → à la place, l'élève commet cette erreur : Un seul électron.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__016`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AQS + 2H+ + 2e− = H2AQS.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__017`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AQS + 2H+ + 2e− = H2AQS.
    → à la place, l'élève commet cette erreur : Un seul électron.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__002`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__003`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydant = espèce qui capte des électrons.
    → à la place, l'élève commet cette erreur : Définit l'oxydant comme une espèce qui cède des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS oxydant, H2AQS réducteur.
    → à la place, l'élève commet cette erreur : Inverse oxydant et réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__004`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydant = espèce qui capte des électrons.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS oxydant, H2AQS réducteur.
    → à la place, l'élève commet cette erreur : Inverse oxydant et réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__005`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS oxydant, H2AQS réducteur.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__006`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydant = espèce qui capte des électrons.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__007`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__008`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__009`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydant = espèce qui capte des électrons.
    → à la place, l'élève commet cette erreur : Définit l'oxydant comme une espèce qui cède des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS oxydant, H2AQS réducteur.
    → à la place, l'élève commet cette erreur : Inverse oxydant et réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__010`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__011`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__012`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydant = espèce qui capte des électrons.
    → à la place, l'élève commet cette erreur : Définit l'oxydant comme une espèce qui cède des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__013`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__014`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS oxydant, H2AQS réducteur.
    → à la place, l'élève commet cette erreur : Inverse oxydant et réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__015`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydant = espèce qui capte des électrons.
    → à la place, l'élève commet cette erreur : Définit l'oxydant comme une espèce qui cède des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__016`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__017`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__002`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction (consommation d'électrons) à la borne positive.
    → à la place, l'élève commet cette erreur : Associe oxydation et borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__003`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction (consommation d'électrons) à la borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__004`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction (consommation d'électrons) à la borne positive.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__005`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction (consommation d'électrons) à la borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__006`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction (consommation d'électrons) à la borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__007`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction (consommation d'électrons) à la borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__008`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction (consommation d'électrons) à la borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__009`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction (consommation d'électrons) à la borne positive.
    → à la place, l'élève commet cette erreur : Associe oxydation et borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__010`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction (consommation d'électrons) à la borne positive.
    → à la place, l'élève commet cette erreur : Associe oxydation et borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__011`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction (consommation d'électrons) à la borne positive.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__012`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction (consommation d'électrons) à la borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__013`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction (consommation d'électrons) à la borne positive.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : BQDS = électrolyte 1.
    → à la place, l'élève commet cette erreur : Répond électrolyte 2.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__014`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réduction (consommation d'électrons) à la borne positive.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__015`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction (consommation d'électrons) à la borne positive.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.
