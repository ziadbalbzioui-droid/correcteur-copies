# Lot 033 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_033.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `des-ecoulements-sanguins__Q1__004`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__005`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli avec vA = vB = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔP = ρHg·g·Δz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__006`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli avec vA = vB = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔP = ρHg·g·Δz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__007`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `des-ecoulements-sanguins__Q1__008`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `des-ecoulements-sanguins__Q1__009`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli avec vA = vB = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔP = ρHg·g·Δz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__010`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__011`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli avec vA = vB = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__012`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli avec vA = vB = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔP = ρHg·g·Δz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__013`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔP = ρHg·g·Δz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__014`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__015`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli avec vA = vB = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔP = ρHg·g·Δz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.
    → à la place, l'élève commet cette erreur : Oublie la conversion mm → m.

### Fiche `des-ecoulements-sanguins__Q1__016`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.

### Fiche `des-ecoulements-sanguins__Q1__017`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `des-ecoulements-sanguins__Q2__002`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PA − PB = ½ρ(vB² − vA²).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).
    → à la place, l'élève commet cette erreur : Multiplie par 133 au lieu de diviser.

### Fiche `des-ecoulements-sanguins__Q2__003`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
    → à la place, l'élève commet cette erreur : Signe inversé (PA − PB négatif).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `des-ecoulements-sanguins__Q2__004`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
    → à la place, l'élève commet cette erreur : Écrit ½ρ(vB − vA)² (carré de la différence).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).
    → à la place, l'élève commet cette erreur : Multiplie par 133 au lieu de diviser.

### Fiche `des-ecoulements-sanguins__Q2__005`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PA − PB = ½ρ(vB² − vA²).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).
    → à la place, l'élève commet cette erreur : Multiplie par 133 au lieu de diviser.

### Fiche `des-ecoulements-sanguins__Q2__006`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
    → à la place, l'élève commet cette erreur : Signe inversé (PA − PB négatif).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 66 mmHg (division par 133).

### Fiche `des-ecoulements-sanguins__Q2__007`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PA − PB = ½ρ(vB² − vA²).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `des-ecoulements-sanguins__Q2__008`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `des-ecoulements-sanguins__Q2__009`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 8,7×10^3 Pa.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 66 mmHg (division par 133).

### Fiche `des-ecoulements-sanguins__Q2__010`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 8,7×10^3 Pa.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).
    → à la place, l'élève commet cette erreur : Multiplie par 133 au lieu de diviser.

### Fiche `des-ecoulements-sanguins__Q2__011`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PA − PB = ½ρ(vB² − vA²).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 66 mmHg (division par 133).

### Fiche `des-ecoulements-sanguins__Q2__012`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).

### Fiche `des-ecoulements-sanguins__Q2__013`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
    → à la place, l'élève commet cette erreur : Écrit ½ρ(vB − vA)² (carré de la différence).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 8,7×10^3 Pa.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 66 mmHg (division par 133).

### Fiche `des-ecoulements-sanguins__Q2__014`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PA − PB = ½ρ(vB² − vA²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 8,7×10^3 Pa.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).
    → à la place, l'élève commet cette erreur : Multiplie par 133 au lieu de diviser.

### Fiche `des-ecoulements-sanguins__Q2__015`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
    → à la place, l'élève commet cette erreur : Écrit ½ρ(vB − vA)² (carré de la différence).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 66 mmHg (division par 133).

### Fiche `des-ecoulements-sanguins__Q2__016`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
    → à la place, l'élève commet cette erreur : Écrit ½ρ(vB − vA)² (carré de la différence).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).
    → à la place, l'élève commet cette erreur : Multiplie par 133 au lieu de diviser.

### Fiche `des-ecoulements-sanguins__Q2__017`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PA − PB = ½ρ(vB² − vA²).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 8,7×10^3 Pa.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 66 mmHg (division par 133).

### Fiche `des-ecoulements-sanguins__Q3__002`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de pression vérifié (≈ 66 > 50 mmHg).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : SB ≈ 0,76 cm² (section avec le rayon dA/2).
    → à la place, l'élève commet cette erreur : Utilise le diamètre au lieu du rayon dans π·r² (≈ 3 cm²).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.
    → à la place, l'élève commet cette erreur : Ne vérifie qu'un ou deux critères avant de conclure.

### Fiche `des-ecoulements-sanguins__Q3__003`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Écrit SB = SA·vB/vA.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.
    → à la place, l'élève commet cette erreur : Ne vérifie qu'un ou deux critères avant de conclure.

### Fiche `des-ecoulements-sanguins__Q3__004`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Écrit SB = SA·vB/vA.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les trois critères sont vérifiés : rétrécissement serré.

### Fiche `des-ecoulements-sanguins__Q3__005`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : SB ≈ 0,76 cm² (section avec le rayon dA/2).
    → à la place, l'élève commet cette erreur : Utilise le diamètre au lieu du rayon dans π·r² (≈ 3 cm²).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.
    → à la place, l'élève commet cette erreur : Ne vérifie qu'un ou deux critères avant de conclure.

### Fiche `des-ecoulements-sanguins__Q3__006`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de vitesse vérifié (4,2 > 4 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Écrit SB = SA·vB/vA.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `des-ecoulements-sanguins__Q3__007`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.
    → à la place, l'élève commet cette erreur : Ne vérifie qu'un ou deux critères avant de conclure.

### Fiche `des-ecoulements-sanguins__Q3__008`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation du débit : SB = SA·vA/vB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les trois critères sont vérifiés : rétrécissement serré.

### Fiche `des-ecoulements-sanguins__Q3__009`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Écrit SB = SA·vB/vA.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : SB ≈ 0,76 cm² (section avec le rayon dA/2).
    → à la place, l'élève commet cette erreur : Utilise le diamètre au lieu du rayon dans π·r² (≈ 3 cm²).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.
    → à la place, l'élève commet cette erreur : Ne vérifie qu'un ou deux critères avant de conclure.

### Fiche `des-ecoulements-sanguins__Q3__010`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de vitesse vérifié (4,2 > 4 m/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de pression vérifié (≈ 66 > 50 mmHg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation du débit : SB = SA·vA/vB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les trois critères sont vérifiés : rétrécissement serré.

### Fiche `des-ecoulements-sanguins__Q3__011`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Écrit SB = SA·vB/vA.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les trois critères sont vérifiés : rétrécissement serré.

### Fiche `des-ecoulements-sanguins__Q3__012`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de vitesse vérifié (4,2 > 4 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation du débit : SB = SA·vA/vB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les trois critères sont vérifiés : rétrécissement serré.

### Fiche `des-ecoulements-sanguins__Q3__013`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de vitesse vérifié (4,2 > 4 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation du débit : SB = SA·vA/vB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les trois critères sont vérifiés : rétrécissement serré.

### Fiche `des-ecoulements-sanguins__Q3__014`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.

### Fiche `des-ecoulements-sanguins__Q3__015`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de vitesse vérifié (4,2 > 4 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation du débit : SB = SA·vA/vB.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : SB ≈ 0,76 cm² (section avec le rayon dA/2).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `des-ecoulements-sanguins__Q3__016`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de vitesse vérifié (4,2 > 4 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation du débit : SB = SA·vA/vB.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : SB ≈ 0,76 cm² (section avec le rayon dA/2).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `des-ecoulements-sanguins__Q3__017`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de vitesse vérifié (4,2 > 4 m/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de pression vérifié (≈ 66 > 50 mmHg).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation du débit : SB = SA·vA/vB.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les trois critères sont vérifiés : rétrécissement serré.
    → à la place, l'élève commet cette erreur : Ne vérifie qu'un ou deux critères avant de conclure.

### Fiche `des-ecoulements-sanguins__Q4__002`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Dit que R est proportionnelle à d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diamètre du capillaire bien plus petit (figure 3).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `des-ecoulements-sanguins__Q4__003`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R inversement proportionnelle à d^4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diamètre du capillaire bien plus petit (figure 3).

### Fiche `des-ecoulements-sanguins__Q4__004`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R inversement proportionnelle à d^4.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diamètre du capillaire bien plus petit (figure 3).
    → à la place, l'élève commet cette erreur : Invoque la longueur sans parler du diamètre.

### Fiche `des-ecoulements-sanguins__Q4__005`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Dit que R est proportionnelle à d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diamètre du capillaire bien plus petit (figure 3).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
