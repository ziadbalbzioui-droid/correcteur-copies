# Lot 026 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_026.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `datation-d-une-roche__Q4__006`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initialement présents désintégrés.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie du noyau ».

### Fiche `datation-d-une-roche__Q4__007`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initialement présents désintégrés.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie du noyau ».

### Fiche `datation-d-une-roche__Q4__008`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__009`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__010`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__011`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__012`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initialement présents désintégrés.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `datation-d-une-roche__Q4__013`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__014`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__015`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__016`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initialement présents désintégrés.

### Fiche `datation-d-une-roche__Q4__017`
Question Q4 (0,25 pt) : Rappeler la définition du temps de demi-vie t1/2.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initialement présents désintégrés.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie du noyau ».

### Fiche `datation-d-une-roche__Q5__002`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation N(n·t1/2) = N0/2^n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n max = 38 (et non 39), justifié par l'encadrement.

### Fiche `datation-d-une-roche__Q5__003`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Écrit N = N0/(2n) au lieu de N0/2^n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
    → à la place, l'élève commet cette erreur : Donne 38 sans justification.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.
    → à la place, l'élève commet cette erreur : Conclut n = 39.

### Fiche `datation-d-une-roche__Q5__004`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Écrit N = N0/(2n) au lieu de N0/2^n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n max = 38 (et non 39), justifié par l'encadrement.

### Fiche `datation-d-une-roche__Q5__005`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Écrit N = N0/(2n) au lieu de N0/2^n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.
    → à la place, l'élève commet cette erreur : Conclut n = 39.

### Fiche `datation-d-une-roche__Q5__006`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation N(n·t1/2) = N0/2^n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n max = 38 (et non 39), justifié par l'encadrement.

### Fiche `datation-d-une-roche__Q5__007`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Écrit N = N0/(2n) au lieu de N0/2^n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.
    → à la place, l'élève commet cette erreur : Conclut n = 39.

### Fiche `datation-d-une-roche__Q5__008`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Écrit N = N0/(2n) au lieu de N0/2^n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n max = 38 (et non 39), justifié par l'encadrement.

### Fiche `datation-d-une-roche__Q5__009`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation N(n·t1/2) = N0/2^n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.
    → à la place, l'élève commet cette erreur : Conclut n = 39.

### Fiche `datation-d-une-roche__Q5__010`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Écrit N = N0/(2n) au lieu de N0/2^n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
    → à la place, l'élève commet cette erreur : Donne 38 sans justification.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.
    → à la place, l'élève commet cette erreur : Conclut n = 39.

### Fiche `datation-d-une-roche__Q5__011`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `datation-d-une-roche__Q5__012`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation N(n·t1/2) = N0/2^n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
    → à la place, l'élève commet cette erreur : Donne 38 sans justification.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.
    → à la place, l'élève commet cette erreur : Conclut n = 39.

### Fiche `datation-d-une-roche__Q5__013`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.

### Fiche `datation-d-une-roche__Q5__014`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation N(n·t1/2) = N0/2^n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n max = 38 (et non 39), justifié par l'encadrement.

### Fiche `datation-d-une-roche__Q5__015`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Écrit N = N0/(2n) au lieu de N0/2^n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `datation-d-une-roche__Q5__016`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n max = 38 (et non 39), justifié par l'encadrement.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `datation-d-une-roche__Q5__017`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation N(n·t1/2) = N0/2^n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n max = 38 (et non 39), justifié par l'encadrement.

### Fiche `datation-d-une-roche__Q6__002`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.

### Fiche `datation-d-une-roche__Q6__003`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.

### Fiche `datation-d-une-roche__Q6__004`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Conclut sans comparer à l'âge du site.

### Fiche `datation-d-une-roche__Q6__005`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Conclut sans comparer à l'âge du site.

### Fiche `datation-d-une-roche__Q6__006`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.

### Fiche `datation-d-une-roche__Q6__007`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Conclut sans comparer à l'âge du site.

### Fiche `datation-d-une-roche__Q6__008`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.

### Fiche `datation-d-une-roche__Q6__009`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Conclut sans comparer à l'âge du site.

### Fiche `datation-d-une-roche__Q6__010`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Conclut sans comparer à l'âge du site.

### Fiche `datation-d-une-roche__Q6__011`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Conclut sans comparer à l'âge du site.

### Fiche `datation-d-une-roche__Q6__012`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Conclut sans comparer à l'âge du site.

### Fiche `datation-d-une-roche__Q6__013`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `datation-d-une-roche__Q6__014`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.

### Fiche `datation-d-une-roche__Q6__015`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.

### Fiche `datation-d-une-roche__Q6__016`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Conclut sans comparer à l'âge du site.

### Fiche `datation-d-une-roche__Q6__017`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Calcule 38/t1/2 ou oublie la puissance de 10.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.
    → à la place, l'élève commet cette erreur : Conclut sans comparer à l'âge du site.

### Fiche `datation-d-une-roche__Q7__002`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : on retrouve −λ·NRb(t), donc solution.
    → à la place, l'élève commet cette erreur : Dérive correctement mais ne conclut pas.

### Fiche `datation-d-une-roche__Q7__003`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : on retrouve −λ·NRb(t), donc solution.
    → à la place, l'élève commet cette erreur : Dérive correctement mais ne conclut pas.

### Fiche `datation-d-une-roche__Q7__004`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte : −λ·NRb(0)·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : on retrouve −λ·NRb(t), donc solution.

### Fiche `datation-d-une-roche__Q7__005`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte : −λ·NRb(0)·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : on retrouve −λ·NRb(t), donc solution.

### Fiche `datation-d-une-roche__Q7__006`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : on retrouve −λ·NRb(t), donc solution.

### Fiche `datation-d-une-roche__Q7__007`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : on retrouve −λ·NRb(t), donc solution.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
