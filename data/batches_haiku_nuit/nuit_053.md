# Lot 053 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_053.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : L'acide azélaïque dans les cosmétiques
Contexte et données : Acide azélaïque HOOC–(CH2)7–COOH : diacide faible AH2, pKa1 = 4,55, pKa2 = 5,50. Nomenclature : nonane = 9 carbones ; acide carboxylique « acide …oïque » ; préfixe di pour 2 groupes identiques. pH de la peau ≈ 4,7. Sérum annoncé à 10 % en masse : flacon de 30,0 mL dilué dans une fiole de 100,0 mL ; Va = 10,0 mL de solution diluée titrés par la soude Cb = 0,200 mol/L ; AH2 + 2HO− → A^2− + 2H2O ; VE = 17,3 mL (méthode des tangentes). dsérum = 1,03 ; ρeau = 1,00 g/mL ; M = 188,2 g/mol ; u(w) = 0,4 %.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__012`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__013`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__014`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__015`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 4,55 et 5,50.
    → à la place, l'élève commet cette erreur : Une seule frontière.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre AH2 / AH− / A^2−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__016`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre AH2 / AH− / A^2−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__017`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre AH2 / AH− / A^2−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__002`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Situer 4,7 dans le diagramme.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AH−.
    → à la place, l'élève commet cette erreur : Répond AH2.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__003`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__004`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__005`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__006`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__007`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__008`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__009`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__010`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Situer 4,7 dans le diagramme.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__011`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Situer 4,7 dans le diagramme.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__012`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Situer 4,7 dans le diagramme.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__013`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__014`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Situer 4,7 dans le diagramme.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AH−.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__015`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Situer 4,7 dans le diagramme.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AH−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__016`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AH−.
    → à la place, l'élève commet cette erreur : Répond AH2.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q5__017`
Question Q5 (0,5 pt) : Déterminer la forme prédominante à pH = 4,7.
Corrigé (pour toi seulement) : 4,55 < 4,7 < 5,50 : AH− prédomine.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Situer 4,7 dans le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AH−.
    → à la place, l'élève commet cette erreur : Répond AH2.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__002`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = Cb·VE·M/2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Utilise le facteur 30/100.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__003`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 17,3 mL (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : VE lu au pH = 7.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = Cb·VE·M/2.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Utilise le facteur 30/100.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__004`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence avec le facteur 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = Cb·VE·M/2.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,33 g dans la prise d'essai.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 (10,0 mL sur 100,0 mL).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,3 g dans le flacon.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__005`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence avec le facteur 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = Cb·VE·M/2.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,3 g dans le flacon.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__006`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = Cb·VE·M/2.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__007`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = Cb·VE·M/2.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__008`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = Cb·VE·M/2.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__009`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = Cb·VE·M/2.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,33 g dans la prise d'essai.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 (10,0 mL sur 100,0 mL).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__010`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = Cb·VE·M/2.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Utilise le facteur 30/100.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__011`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = Cb·VE·M/2.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__012`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 17,3 mL (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = Cb·VE·M/2.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Utilise le facteur 30/100.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,3 g dans le flacon.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__013`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence avec le facteur 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = Cb·VE·M/2.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,33 g dans la prise d'essai.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 (10,0 mL sur 100,0 mL).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,3 g dans le flacon.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__014`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 17,3 mL (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : VE lu au pH = 7.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (6,5 g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = Cb·VE·M/2.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 0,33 g dans la prise d'essai.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Utilise le facteur 30/100.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,3 g dans le flacon.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__015`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence avec le facteur 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = Cb·VE·M/2.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,33 g dans la prise d'essai.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 (10,0 mL sur 100,0 mL).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,3 g dans le flacon.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__016`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 17,3 mL (tangentes ou dérivée).
    → à la place, l'élève commet cette erreur : VE lu au pH = 7.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = Cb·VE·M/2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,33 g dans la prise d'essai.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur 10 (10,0 mL sur 100,0 mL).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,3 g dans le flacon.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q7__017`
Question Q7 (1,5 pt) : Montrer, avec les résultats du titrage, que la masse d'acide azélaïque d'un flacon vaut 3,3 g. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 17,3 mL. Équivalence : n(AH2) = Cb·VE/2 ⇒ m = Cb·VE·M/2 = 0,200×17,3×10^−3×188,2/2 ≈ 0,33 g dans 10,0 mL. Fiole de 100,0 mL : ×10 ⇒ 3,3 g dans le flacon.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 17,3 mL (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence avec le facteur 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = Cb·VE·M/2.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,33 g dans la prise d'essai.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 10 (10,0 mL sur 100,0 mL).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,3 g dans le flacon.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__002`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Conclut non conforme car 10,5 ≠ 10.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__003`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Conclut non conforme car 10,5 ≠ 10.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__004`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 10 % en tenant compte de u(w) : cohérent.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__005`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__006`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 10 % en tenant compte de u(w) : cohérent.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__007`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__008`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 10 % en tenant compte de u(w) : cohérent.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__009`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse du sérum ≈ 30,9 g (densité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 10,5 %.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 10 % en tenant compte de u(w) : cohérent.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__010`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse du sérum ≈ 30,9 g (densité).
    → à la place, l'élève commet cette erreur : Divise par 30,0 mL (oublie la densité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 10,5 %.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Conclut non conforme car 10,5 ≠ 10.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__011`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse du sérum ≈ 30,9 g (densité).
    → à la place, l'élève commet cette erreur : Divise par 30,0 mL (oublie la densité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 10,5 %.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__012`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse du sérum ≈ 30,9 g (densité).
    → à la place, l'élève commet cette erreur : Divise par 30,0 mL (oublie la densité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : w ≈ 10,5 %.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q8__013`
Question Q8 (0,75 pt) : En déduire si le pourcentage massique expérimental est cohérent avec les 10 % annoncés.
Corrigé (pour toi seulement) : msérum = d·ρeau·V = 1,03×1,00×30,0 = 30,9 g ; w = 3,3/30,9 ≈ 10,5 % ± 0,4 % : z = 0,5/0,4 ≈ 1,3 < 2, cohérent avec 10 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse du sérum ≈ 30,9 g (densité).
    → à la place, l'élève commet cette erreur : Divise par 30,0 mL (oublie la densité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : w ≈ 10,5 %.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 10 % en tenant compte de u(w) : cohérent.
    → à la place, l'élève commet cette erreur : Conclut non conforme car 10,5 ≠ 10.
