# Lot 039 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_039.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `etude-d-un-herbicide__Q5__016`
Question Q5 (0,75 pt) : Déterminer la concentration Cap d'acide pélargonique dans la solution commerciale.
Corrigé (pour toi seulement) : Équivalence : CapS·VS = C·VE ⇒ CapS = 1,00×10^−2×14,4/5,0 = 2,88×10^−2 mol/L ; Cap = 10·CapS ≈ 2,9×10^−1 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence (1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CapS ≈ 2,9×10^−2 mol/L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution : Cap ≈ 2,9×10^−1 mol/L.

### Fiche `etude-d-un-herbicide__Q5__017`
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

### Fiche `etude-d-un-herbicide__Q6__002`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2 ≤ 2 : cohérent.
    → à la place, l'élève commet cette erreur : Conclut sans calculer z.

### Fiche `etude-d-un-herbicide__Q6__003`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2 ≤ 2 : cohérent.
    → à la place, l'élève commet cette erreur : Conclut sans calculer z.

### Fiche `etude-d-un-herbicide__Q6__004`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__005`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2 ≤ 2 : cohérent.
    → à la place, l'élève commet cette erreur : Conclut sans calculer z.

### Fiche `etude-d-un-herbicide__Q6__006`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__007`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 45,5 g/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__008`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__009`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__010`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__011`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__012`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 45,5 g/L.
    → à la place, l'élève commet cette erreur : Divise par M au lieu de multiplier.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__013`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2 ≤ 2 : cohérent.
    → à la place, l'élève commet cette erreur : Conclut sans calculer z.

### Fiche `etude-d-un-herbicide__Q6__014`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 45,5 g/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2 ≤ 2 : cohérent.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `etude-d-un-herbicide__Q6__015`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cm ≈ 45,5 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q6__016`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 45,5 g/L.
    → à la place, l'élève commet cette erreur : Divise par M au lieu de multiplier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2 ≤ 2 : cohérent.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `etude-d-un-herbicide__Q6__017`
Question Q6 (0,5 pt) : Vérifier si le résultat est cohérent avec l'indication du fabricant (43,06 g/L).
Corrigé (pour toi seulement) : Cm = Cap·M = 0,288×158 ≈ 45,5 g/L ; z = |45,5 − 43,06|/1,2 ≈ 2,0 ≤ 2 : cohérent (limite).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm ≈ 45,5 g/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2 ≤ 2 : cohérent.

### Fiche `etude-d-un-herbicide__Q7__002`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHE ≈ 8,6.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `etude-d-un-herbicide__Q7__003`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHE ≈ 8,6.
    → à la place, l'élève commet cette erreur : Ne lit pas le pH à l'équivalence.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur TA (zone contenant pHE).

### Fiche `etude-d-un-herbicide__Q7__004`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHE ≈ 8,6.
    → à la place, l'élève commet cette erreur : Ne lit pas le pH à l'équivalence.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur TA (zone contenant pHE).

### Fiche `etude-d-un-herbicide__Q7__005`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHE ≈ 8,6.
    → à la place, l'élève commet cette erreur : Ne lit pas le pH à l'équivalence.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `etude-d-un-herbicide__Q7__006`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHE ≈ 8,6.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `etude-d-un-herbicide__Q7__007`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHE ≈ 8,6.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `etude-d-un-herbicide__Q7__008`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHE ≈ 8,6.
    → à la place, l'élève commet cette erreur : Ne lit pas le pH à l'équivalence.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `etude-d-un-herbicide__Q7__009`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHE ≈ 8,6.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `etude-d-un-herbicide__Q7__010`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHE ≈ 8,6.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).
    → à la place, l'élève commet cette erreur : Choisit le BBT car « neutre ».

### Fiche `etude-d-un-herbicide__Q7__011`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHE ≈ 8,6.
    → à la place, l'élève commet cette erreur : Ne lit pas le pH à l'équivalence.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur TA (zone contenant pHE).

### Fiche `etude-d-un-herbicide__Q7__012`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHE ≈ 8,6.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur TA (zone contenant pHE).

### Fiche `etude-d-un-herbicide__Q7__013`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHE ≈ 8,6.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur TA (zone contenant pHE).

### Fiche `etude-d-un-herbicide__Q7__014`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHE ≈ 8,6.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur TA (zone contenant pHE).

### Fiche `etude-d-un-herbicide__Q7__015`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pHE ≈ 8,6.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).
    → à la place, l'élève commet cette erreur : Choisit le BBT car « neutre ».

### Fiche `etude-d-un-herbicide__Q7__016`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHE ≈ 8,6.
    → à la place, l'élève commet cette erreur : Ne lit pas le pH à l'équivalence.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Indicateur TA (zone contenant pHE).
    → à la place, l'élève commet cette erreur : Choisit le BBT car « neutre ».

### Fiche `etude-d-un-herbicide__Q7__017`
Question Q7 (0,5 pt) : Choisir l'indicateur coloré adapté au titrage. Justifier.
Corrigé (pour toi seulement) : pH à l'équivalence ≈ 8,6, compris dans la zone de virage de l'indicateur TA (8,2–9,8).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : pHE ≈ 8,6.
    → à la place, l'élève commet cette erreur : Ne lit pas le pH à l'équivalence.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Indicateur TA (zone contenant pHE).

### Fiche `etude-d-un-herbicide__Q8__002`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Incolore → rose.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `etude-d-un-herbicide__Q8__003`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Incolore → rose.
    → à la place, l'élève commet cette erreur : Rose → incolore.

### Fiche `etude-d-un-herbicide__Q8__004`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__005`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__006`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Incolore → rose.
    → à la place, l'élève commet cette erreur : Rose → incolore.

### Fiche `etude-d-un-herbicide__Q8__007`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__008`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Incolore → rose.
    → à la place, l'élève commet cette erreur : Rose → incolore.

### Fiche `etude-d-un-herbicide__Q8__009`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__010`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__011`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__012`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Incolore → rose.
    → à la place, l'élève commet cette erreur : Rose → incolore.

### Fiche `etude-d-un-herbicide__Q8__013`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__014`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Incolore → rose.
    → à la place, l'élève commet cette erreur : Rose → incolore.

### Fiche `etude-d-un-herbicide__Q8__015`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__016`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.

### Fiche `etude-d-un-herbicide__Q8__017`
Question Q8 (0,25 pt) : Préciser le changement de couleur observé à l'équivalence.
Corrigé (pour toi seulement) : Incolore → rose.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Incolore → rose.
