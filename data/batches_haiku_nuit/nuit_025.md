# Lot 025 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_025.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Datation d'une roche du site de Meymac
Contexte et données : Datation au strontium 87 issu de la désintégration du rubidium 87. Données : t1/2(Rb87) = 49,2×10^9 a ; λ = 1,41×10^−11 a^−1 ; datation d'un échantillon de 1 g possible tant qu'il reste au moins Nmin = 2,0×10^9 noyaux de Rb87. Extrait du diagramme (N,Z) : la flèche part de Rb(87,37) vers Sr(87,38). Échantillon de 1 g contenant à sa formation NRb(0) = 5,8×10^20 noyaux ; le rapport 5,8×10^20 / 2,0×10^9 est compris entre 2^38 et 2^39. Le site a plusieurs centaines de millions d'années. Équation différentielle : dNRb/dt = −λ·NRb. Équation 1 : NSr(t) = NSr(0) + NSr formé(t). Équation 3 : y = b + (e^(λt) − 1)·x. Modélisation des mesures (figure 1) : y = 0,7105 + 0,0042·x.

### Fiche `datation-d-une-roche__Q1__004`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__005`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même nombre de protons, nombre de neutrons différent.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `datation-d-une-roche__Q1__006`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__007`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__008`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__009`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même nombre de protons, nombre de neutrons différent.
    → à la place, l'élève commet cette erreur : Même nombre de masse A et Z différent (confusion avec isobares).

### Fiche `datation-d-une-roche__Q1__010`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même nombre de protons, nombre de neutrons différent.
    → à la place, l'élève commet cette erreur : Même nombre de masse A et Z différent (confusion avec isobares).

### Fiche `datation-d-une-roche__Q1__011`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__012`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même nombre de protons, nombre de neutrons différent.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `datation-d-une-roche__Q1__013`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__014`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__015`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__016`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même nombre de protons, nombre de neutrons différent.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `datation-d-une-roche__Q1__017`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même nombre de protons, nombre de neutrons différent.
    → à la place, l'élève commet cette erreur : Même nombre de masse A et Z différent (confusion avec isobares).

### Fiche `datation-d-une-roche__Q2__002`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).

### Fiche `datation-d-une-roche__Q2__003`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils Sr-87 correctement identifié sur le diagramme.
    → à la place, l'élève commet cette erreur : Prend Kr-87 comme noyau fils (lecture du diagramme dans le mauvais sens).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).

### Fiche `datation-d-une-roche__Q2__004`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec e(0,−1) (conservation de A et Z).

### Fiche `datation-d-une-roche__Q2__005`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils Sr-87 correctement identifié sur le diagramme.
    → à la place, l'élève commet cette erreur : Prend Kr-87 comme noyau fils (lecture du diagramme dans le mauvais sens).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec e(0,−1) (conservation de A et Z).

### Fiche `datation-d-une-roche__Q2__006`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils Sr-87 correctement identifié sur le diagramme.
    → à la place, l'élève commet cette erreur : Prend Kr-87 comme noyau fils (lecture du diagramme dans le mauvais sens).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).

### Fiche `datation-d-une-roche__Q2__007`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `datation-d-une-roche__Q2__008`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils Sr-87 correctement identifié sur le diagramme.
    → à la place, l'élève commet cette erreur : Prend Kr-87 comme noyau fils (lecture du diagramme dans le mauvais sens).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `datation-d-une-roche__Q2__009`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils Sr-87 correctement identifié sur le diagramme.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec e(0,−1) (conservation de A et Z).

### Fiche `datation-d-une-roche__Q2__010`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec e(0,−1) (conservation de A et Z).

### Fiche `datation-d-une-roche__Q2__011`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils Sr-87 correctement identifié sur le diagramme.
    → à la place, l'élève commet cette erreur : Prend Kr-87 comme noyau fils (lecture du diagramme dans le mauvais sens).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).

### Fiche `datation-d-une-roche__Q2__012`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).

### Fiche `datation-d-une-roche__Q2__013`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `datation-d-une-roche__Q2__014`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec e(0,−1) (conservation de A et Z).

### Fiche `datation-d-une-roche__Q2__015`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec e(0,−1) (conservation de A et Z).

### Fiche `datation-d-une-roche__Q2__016`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils Sr-87 correctement identifié sur le diagramme.
    → à la place, l'élève commet cette erreur : Prend Kr-87 comme noyau fils (lecture du diagramme dans le mauvais sens).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec e(0,−1) (conservation de A et Z).
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).

### Fiche `datation-d-une-roche__Q2__017`
Question Q2 (0,5 pt) : Écrire l'équation de la désintégration du rubidium 87 indiquée par la flèche sur l'extrait du diagramme (N,Z) (de Rb-87 vers Sr-87).
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils Sr-87 correctement identifié sur le diagramme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec e(0,−1) (conservation de A et Z).

### Fiche `datation-d-une-roche__Q3__002`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Répond β+.

### Fiche `datation-d-une-roche__Q3__003`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `datation-d-une-roche__Q3__004`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation-d-une-roche__Q3__005`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Répond « fission ».

### Fiche `datation-d-une-roche__Q3__006`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.

### Fiche `datation-d-une-roche__Q3__007`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation-d-une-roche__Q3__008`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation-d-une-roche__Q3__009`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation-d-une-roche__Q3__010`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Répond β+.

### Fiche `datation-d-une-roche__Q3__011`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation-d-une-roche__Q3__012`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Répond β+.

### Fiche `datation-d-une-roche__Q3__013`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Répond β+.

### Fiche `datation-d-une-roche__Q3__014`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation-d-une-roche__Q3__015`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité β−.

### Fiche `datation-d-une-roche__Q3__016`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Répond β+.

### Fiche `datation-d-une-roche__Q3__017`
Question Q3 (0,25 pt) : Préciser à quel type de désintégration correspond cette transformation nucléaire.
Corrigé (pour toi seulement) : Particule émise : électron → radioactivité β−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Répond β+.

### Fiche `datation-d-une-roche__Q4__002`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initialement présents désintégrés.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `datation-d-une-roche__Q4__003`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__004`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initialement présents désintégrés.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie du noyau ».

### Fiche `datation-d-une-roche__Q4__005`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.
