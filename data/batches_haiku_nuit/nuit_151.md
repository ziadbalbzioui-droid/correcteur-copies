# Lot 151 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_151.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Satellites de communication
Contexte et données : Satellite de masse m sur orbite circulaire géostationnaire d'altitude h, soumis uniquement à la force gravitationnelle de la Terre (centre O, masse MT, rayon RT). Repère de Frenet (S, uN, uT). Document : les satellites géostationnaires survolent toujours la même zone (antenne fixe, large couverture, peu de satellites suffisent) ; les satellites LEO (400 à 1 000 km) ont un délai de transmission plus court mais il en faut des milliers (encombrement, pannes, débris, impact environnemental). Figure 1 : T² en fonction de r³ est une droite passant par l'origine, coefficient directeur k = 9,85×10^−14 s²·m^−3. Données : G = 6,67×10^−11 SI ; RT = 6,38×10^3 km ; période de rotation de la Terre TT = 23 h 56 min 4 s ; c = 3,00×10^8 m/s.

### Fiche `satellites-de-communication__Q5__016`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée d'un tour complet autour de la Terre.

### Fiche `satellites-de-communication__Q5__017`
Question Q5 (0,25 pt) : Définir la période de révolution T du satellite.
Corrigé (pour toi seulement) : Durée nécessaire pour que le satellite fasse un tour complet autour de la Terre (de son centre O).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée d'un tour complet autour de la Terre.
    → à la place, l'élève commet cette erreur : Confond avec la période de rotation du satellite sur lui-même.

### Fiche `satellites-de-communication__Q6__002`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Prend T = 24 h exactement ou T = 365 jours.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h = (T²/k)^(1/3) − RT.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__003`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Utiliser la 3e loi de Kepler T²/r³ = 4π²/(G·MT) (mais MT non donnée).. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géostationnaire ⇒ T = TT.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__004`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exploitation de la figure : T² = k·r³ (proportionnalité).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Prend T = 24 h exactement ou T = 365 jours.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__005`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exploitation de la figure : T² = k·r³ (proportionnalité).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
    → à la place, l'élève commet cette erreur : Garde T en heures.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__006`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Prend T = 24 h exactement ou T = 365 jours.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__007`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exploitation de la figure : T² = k·r³ (proportionnalité).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h ≈ 3,59×10^7 m ≈ 36 000 km.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `satellites-de-communication__Q6__008`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exploitation de la figure : T² = k·r³ (proportionnalité).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Prend T = 24 h exactement ou T = 365 jours.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
    → à la place, l'élève commet cette erreur : Garde T en heures.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h ≈ 3,59×10^7 m ≈ 36 000 km.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `satellites-de-communication__Q6__009`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__010`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__011`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géostationnaire ⇒ T = TT.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
    → à la place, l'élève commet cette erreur : Garde T en heures.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h ≈ 3,59×10^7 m ≈ 36 000 km.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `satellites-de-communication__Q6__012`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exploitation de la figure : T² = k·r³ (proportionnalité).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Prend T = 24 h exactement ou T = 365 jours.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
    → à la place, l'élève commet cette erreur : Garde T en heures.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h ≈ 3,59×10^7 m ≈ 36 000 km.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `satellites-de-communication__Q6__013`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Prend T = 24 h exactement ou T = 365 jours.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h = (T²/k)^(1/3) − RT.
    → à la place, l'élève commet cette erreur : Prend une racine carrée au lieu d'une racine cubique.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__014`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géostationnaire ⇒ T = TT.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__015`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Prend T = 24 h exactement ou T = 365 jours.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
    → à la place, l'élève commet cette erreur : Garde T en heures.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h = (T²/k)^(1/3) − RT.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q6__016`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exploitation de la figure : T² = k·r³ (proportionnalité).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géostationnaire ⇒ T = TT.
    → à la place, l'élève commet cette erreur : Prend T = 24 h exactement ou T = 365 jours.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion TT = 86 164 s et RT en m.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h ≈ 3,59×10^7 m ≈ 36 000 km.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `satellites-de-communication__Q6__017`
Question Q6 (1,25 pt) : Montrer que l'altitude h du satellite géostationnaire est environ 36 000 km.
Corrigé (pour toi seulement) : Droite passant par l'origine : T² = k·r³ ⇒ r = (T²/k)^(1/3), h = r − RT. Géostationnaire : T = TT = 23 h 56 min 4 s = 86 164 s. h = (86164²/9,85×10^−14)^(1/3) − 6,38×10^6 ≈ 3,59×10^7 m ≈ 36 000 km.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exploitation de la figure : T² = k·r³ (proportionnalité).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Géostationnaire ⇒ T = TT.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion TT = 86 164 s et RT en m.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h = (T²/k)^(1/3) − RT.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h ≈ 3,59×10^7 m ≈ 36 000 km.

### Fiche `satellites-de-communication__Q7__002`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = h/c.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt1 ≈ 0,12 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).

### Fiche `satellites-de-communication__Q7__003`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).

### Fiche `satellites-de-communication__Q7__004`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Écrit Δt = c/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt2 ≈ 3,3×10^−3 s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `satellites-de-communication__Q7__005`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Écrit Δt = c/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt2 ≈ 3,3×10^−3 s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `satellites-de-communication__Q7__006`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Écrit Δt = c/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
    → à la place, l'élève commet cette erreur : Utilise h en km sans conversion (Δt1 ≈ 1,2×10^−4 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt2 ≈ 3,3×10^−3 s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).

### Fiche `satellites-de-communication__Q7__007`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Écrit Δt = c/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
    → à la place, l'élève commet cette erreur : Utilise h en km sans conversion (Δt1 ≈ 1,2×10^−4 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt2 ≈ 3,3×10^−3 s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `satellites-de-communication__Q7__008`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = h/c.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt1 ≈ 0,12 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).

### Fiche `satellites-de-communication__Q7__009`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Écrit Δt = c/h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt1 ≈ 0,12 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `satellites-de-communication__Q7__010`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
    → à la place, l'élève commet cette erreur : Utilise h en km sans conversion (Δt1 ≈ 1,2×10^−4 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).

### Fiche `satellites-de-communication__Q7__011`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = h/c.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt1 ≈ 0,12 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).

### Fiche `satellites-de-communication__Q7__012`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
    → à la place, l'élève commet cette erreur : Utilise h en km sans conversion (Δt1 ≈ 1,2×10^−4 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt2 ≈ 3,3×10^−3 s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `satellites-de-communication__Q7__013`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = h/c.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt1 ≈ 0,12 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).

### Fiche `satellites-de-communication__Q7__014`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt1 ≈ 0,12 s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `satellites-de-communication__Q7__015`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = h/c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
    → à la place, l'élève commet cette erreur : Utilise h en km sans conversion (Δt1 ≈ 1,2×10^−4 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).

### Fiche `satellites-de-communication__Q7__016`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).

### Fiche `satellites-de-communication__Q7__017`
Question Q7 (1 pt) : Comparer la durée de transmission Δt1 vers un satellite géostationnaire à celle Δt2 vers un satellite LEO à 1 000 km.
Corrigé (pour toi seulement) : Δt1 = h1/c = 3,59×10^7/3,00×10^8 ≈ 0,120 s ; Δt2 = 1,00×10^6/3,00×10^8 ≈ 3,33×10^−3 s. Δt2 ≈ Δt1/36 : transmission environ 36 fois plus rapide avec un LEO.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = h/c.
    → à la place, l'élève commet cette erreur : Écrit Δt = c/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt1 ≈ 0,12 s.
    → à la place, l'élève commet cette erreur : Utilise h en km sans conversion (Δt1 ≈ 1,2×10^−4 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt2 ≈ 3,3×10^−3 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison chiffrée (rapport ≈ 36) ou explicite (Δt2 << Δt1).
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `satellites-de-communication__Q8__002`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__003`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les durées calculées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : milliers de satellites nécessaires.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.
    → à la place, l'élève commet cette erreur : Oublie l'impact environnemental et les débris.

### Fiche `satellites-de-communication__Q8__004`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
    → à la place, l'élève commet cette erreur : Inverse les avantages des deux types de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les durées calculées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `satellites-de-communication__Q8__005`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__006`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__007`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
    → à la place, l'élève commet cette erreur : Inverse les avantages des deux types de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les durées calculées.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage LEO : délai faible (lien avec Q7).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : milliers de satellites nécessaires.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__008`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__009`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__010`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__011`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
    → à la place, l'élève commet cette erreur : Inverse les avantages des deux types de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__012`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage LEO : délai faible (lien avec Q7).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `satellites-de-communication__Q8__013`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__014`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__015`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les durées calculées.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.
    → à la place, l'élève commet cette erreur : Oublie l'impact environnemental et les débris.

### Fiche `satellites-de-communication__Q8__016`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage LEO : délai faible (lien avec Q7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.

### Fiche `satellites-de-communication__Q8__017`
Question Q8 (1,25 pt) : Donner les avantages et les inconvénients des satellites géostationnaires et LEO pour la transmission Internet.
Corrigé (pour toi seulement) : Géostationnaire : fixe par rapport au sol (antenne fixe), large couverture, peu de satellites ; mais délai élevé (≈ 120 ms). LEO : délai très faible (≈ 3,3 ms) ; mais faible couverture par satellite, milliers nécessaires, débris, pannes, impact environnemental.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage géostationnaire : antenne fixe / large couverture / peu de satellites.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient géostationnaire : délai de transmission élevé (lien avec Q7).
    → à la place, l'élève commet cette erreur : Ne fait pas le lien avec les durées calculées.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage LEO : délai faible (lien avec Q7).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : milliers de satellites nécessaires.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient LEO : débris, pannes, encombrement, impact environnemental.
