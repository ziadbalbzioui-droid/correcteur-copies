# Lot 034 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_034.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Des écoulements sanguins
Contexte et données : Bernoulli sur une ligne de courant : PA + ρ·g·zA + ½ρvA² = PB + ρ·g·zB + ½ρvB². 1 mmHg = différence de pression entre deux points d'une colonne de mercure immobile séparés de 1 mm. En statique, vA = vB = 0. ρsang = 1,05×10^3 kg/m³ ; ρHg = 13,6×10^3 kg/m³ ; g = 9,81 N/kg. Valve aortique modélisée par des cylindres de diamètres dA et dB, écoulement horizontal. Rétrécissement serré si : vitesse maximale > 4 m/s en sortie de valve ; différence de pression > 50 mmHg ; section en B < 1 cm². Patient : vA = 1,0 m/s, vB = 4,2 m/s, dA = 20,2 mm. Partie B, loi de Poiseuille : |ΔP| = R·Dv avec R = 64·η·L/(π·d^4) selon l'énoncé (R inversement proportionnelle à d^4). P1 (artère) = 16,0×10^3 Pa ; P2 (veine) = 1,3×10^3 Pa ; résistance d'un capillaire R = 1,0×10^16 SI ; débit dans l'artère 5×10^−6 m³/s ; le texte parle d'un réseau de plusieurs millions de capillaires ; sur la figure 3, le diamètre d'un capillaire est très inférieur à celui d'une artère ou d'une veine.

### Fiche `des-ecoulements-sanguins__Q4__006`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R inversement proportionnelle à d^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__007`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R inversement proportionnelle à d^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__008`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Dit que R est proportionnelle à d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__009`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__010`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R inversement proportionnelle à d^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__011`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__012`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R inversement proportionnelle à d^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__013`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Dit que R est proportionnelle à d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__014`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Dit que R est proportionnelle à d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diamètre du capillaire bien plus petit (figure 3).
    → à la place, l'élève commet cette erreur : Invoque la longueur sans parler du diamètre.

### Fiche `des-ecoulements-sanguins__Q4__015`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__016`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Dit que R est proportionnelle à d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diamètre du capillaire bien plus petit (figure 3).
    → à la place, l'élève commet cette erreur : Invoque la longueur sans parler du diamètre.

### Fiche `des-ecoulements-sanguins__Q4__017`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diamètre du capillaire bien plus petit (figure 3).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `des-ecoulements-sanguins__Q5__002`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−12.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__003`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
    → à la place, l'élève commet cette erreur : Dv = R·ΔP.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−12.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m³/s.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `des-ecoulements-sanguins__Q5__004`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dv = |ΔP|/R.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−12.
    → à la place, l'élève commet cette erreur : Utilise P1 seul au lieu de P1 − P2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m³/s.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `des-ecoulements-sanguins__Q5__005`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__006`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__007`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dv = |ΔP|/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__008`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
    → à la place, l'élève commet cette erreur : Dv = R·ΔP.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m³/s.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `des-ecoulements-sanguins__Q5__009`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dv = |ΔP|/R.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−12.
    → à la place, l'élève commet cette erreur : Utilise P1 seul au lieu de P1 − P2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__010`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dv = |ΔP|/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m³/s.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `des-ecoulements-sanguins__Q5__011`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
    → à la place, l'élève commet cette erreur : Dv = R·ΔP.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m³/s.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `des-ecoulements-sanguins__Q5__012`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
    → à la place, l'élève commet cette erreur : Dv = R·ΔP.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__013`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dv = |ΔP|/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__014`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dv = |ΔP|/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__015`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dv = |ΔP|/R.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−12.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m³/s.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `des-ecoulements-sanguins__Q5__016`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
    → à la place, l'élève commet cette erreur : Dv = R·ΔP.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−12.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__017`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dv = |ΔP|/R.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q6__002`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__003`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__004`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC ≈ 3×10^6.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__005`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC ≈ 3×10^6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__006`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__007`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC ≈ 3×10^6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__008`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__009`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
    → à la place, l'élève commet cette erreur : Rapport inversé (NC ≈ 3×10^−7).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC ≈ 3×10^6.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__010`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
    → à la place, l'élève commet cette erreur : Rapport inversé (NC ≈ 3×10^−7).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__011`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
    → à la place, l'élève commet cette erreur : Rapport inversé (NC ≈ 3×10^−7).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC ≈ 3×10^6.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord avec « plusieurs millions ».
    → à la place, l'élève commet cette erreur : Pas de comparaison au texte.

### Fiche `des-ecoulements-sanguins__Q6__012`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__013`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__014`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC ≈ 3×10^6.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord avec « plusieurs millions ».
    → à la place, l'élève commet cette erreur : Pas de comparaison au texte.

### Fiche `des-ecoulements-sanguins__Q6__015`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
    → à la place, l'élève commet cette erreur : Rapport inversé (NC ≈ 3×10^−7).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord avec « plusieurs millions ».
    → à la place, l'élève commet cette erreur : Pas de comparaison au texte.

### Fiche `des-ecoulements-sanguins__Q6__016`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__017`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC ≈ 3×10^6.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord avec « plusieurs millions ».
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

---
## Exercice : Eau de Quinton
Contexte et données : Conductivités molaires ioniques (S·m²/mol) : Cl− 7,63×10^−3 ; Ag+ 6,19×10^−3 ; NO3− 7,14×10^−3 ; Na+ 5,01×10^−3. M(Cl) = 35,5 g/mol ; eau de mer bretonne : 19,4 g/L d'ions chlorure ; sang : 100 à 110 mmol/L ; isotonique si [Cl−] est dans cet intervalle. Eau de Quinton isotonique = eau commerciale (hypertonique, assimilée à l'eau de mer) diluée 5 fois. Titrage : V1 = 10,0 mL d'eau hypertonique + 200 mL d'eau, titrés par le nitrate d'argent C2 = 3,00×10^−1 mol/L ; précipité AgCl. Simulation Python (figure 2) : A diminue puis devient nulle après l'équivalence ; B nulle jusqu'à l'équivalence puis croît ; C croît en permanence ; D constante. Ligne 15 : V_E = … Figure A1 : la conductivité diminue puis augmente, équivalence à VE = 18,0 mL. u(C) = C·√((u(V1)/V1)² + (u(VE)/VE)² + (u(C2)/C2)²), avec u(VE) = 0,5 mL, u(V1) = 0,02 mL, u(C2) = 2×10^−3 mol/L.

### Fiche `eau-de-quinton__Q1__002`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 20,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q1__003`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 20,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q1__004`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `eau-de-quinton__Q1__005`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 20,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q1__006`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 20,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q1__007`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.
