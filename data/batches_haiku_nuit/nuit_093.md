# Lot 093 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_093.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le cyclotron Arronax
Contexte et données : Cyclotron : ions H− accélérés entre deux plaques (zone accélératrice), émis en O sans vitesse initiale, axe Ox orienté dans le sens du mouvement. Données : m = 1,67×10^−27 kg ; q = −e = −1,6×10^−19 C ; d = 5,0 mm ; U = 65 kV ; E = U/d ; 1 eV = 1,60×10^−19 J ; g = 9,81 N/kg. À chaque passage entre les plaques, gain d'énergie cinétique 1,0×10^−14 J ; deux passages par tour ; énergie cinétique de sortie 70 MeV. Partie 2 : O (Z = 8), F (Z = 9) ; E = h·c/λ, h = 6,63×10^−34 J·s ; protons H(1,1) sur cible d'oxygène 18, avec production d'un neutron. Le fluor 18 se désintègre par radioactivité β+, photons d'énergie moyenne 511 keV ; domaine gamma pour λ < 10^−11 m environ. Examen : injection, 1 h d'attente, 30 min de clichés, sortie à 2 h. dN/dt = −λN ; t1/2 = ln2/λ. Lectures graphiques : t1/2 ≈ 6 500 s ; à t = 5 400 s, il reste 57 % des noyaux.

### Fiche `le-cyclotron-arronax__Q7__012`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^6 du MeV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
    → à la place, l'élève commet cette erreur : Oublie les deux passages par tour (1 120 tours).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N = 560 tours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-cyclotron-arronax__Q7__013`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^6 du MeV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux passages par tour.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N = 560 tours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-cyclotron-arronax__Q7__014`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
    → à la place, l'élève commet cette erreur : Oublie les deux passages par tour (1 120 tours).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N = 560 tours.

### Fiche `le-cyclotron-arronax__Q7__015`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^6 du MeV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux passages par tour.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N = 560 tours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-cyclotron-arronax__Q7__016`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^6 du MeV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
    → à la place, l'élève commet cette erreur : Oublie les deux passages par tour (1 120 tours).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N = 560 tours.

### Fiche `le-cyclotron-arronax__Q7__017`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N = 560 tours.

### Fiche `le-cyclotron-arronax__Q8__002`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs et produits corrects.
    → à la place, l'élève commet cette erreur : Oublie le neutron.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q8__003`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de A et Z vérifiée.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `le-cyclotron-arronax__Q8__004`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs et produits corrects.
    → à la place, l'élève commet cette erreur : Oublie le neutron.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q8__005`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q8__006`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q8__007`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de A et Z vérifiée.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `le-cyclotron-arronax__Q8__008`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs et produits corrects.
    → à la place, l'élève commet cette erreur : Oublie le neutron.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de A et Z vérifiée.
    → à la place, l'élève commet cette erreur : Écrit F(19,9).

### Fiche `le-cyclotron-arronax__Q8__009`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs et produits corrects.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de A et Z vérifiée.
    → à la place, l'élève commet cette erreur : Écrit F(19,9).

### Fiche `le-cyclotron-arronax__Q8__010`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q8__011`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q8__012`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs et produits corrects.
    → à la place, l'élève commet cette erreur : Oublie le neutron.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de A et Z vérifiée.
    → à la place, l'élève commet cette erreur : Écrit F(19,9).

### Fiche `le-cyclotron-arronax__Q8__013`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs et produits corrects.
    → à la place, l'élève commet cette erreur : Oublie le neutron.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de A et Z vérifiée.
    → à la place, l'élève commet cette erreur : Écrit F(19,9).

### Fiche `le-cyclotron-arronax__Q8__014`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q8__015`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs et produits corrects.
    → à la place, l'élève commet cette erreur : Oublie le neutron.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q8__016`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q8__017`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de A et Z vérifiée.

### Fiche `le-cyclotron-arronax__Q9__002`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Positon, symbole e(0,+1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils O(18,8).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée (A et Z).

### Fiche `le-cyclotron-arronax__Q9__003`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Positon, symbole e(0,+1).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée (A et Z).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `le-cyclotron-arronax__Q9__004`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Positon, symbole e(0,+1).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée (A et Z).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `le-cyclotron-arronax__Q9__005`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée (A et Z).

### Fiche `le-cyclotron-arronax__Q9__006`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée (A et Z).

### Fiche `le-cyclotron-arronax__Q9__007`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Positon, symbole e(0,+1).
    → à la place, l'élève commet cette erreur : Électron e(0,−1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils O(18,8).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée (A et Z).
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `le-cyclotron-arronax__Q9__008`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils O(18,8).
    → à la place, l'élève commet cette erreur : Noyau fils Ne(18,10).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée (A et Z).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `le-cyclotron-arronax__Q9__009`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée (A et Z).

### Fiche `le-cyclotron-arronax__Q9__010`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Positon, symbole e(0,+1).
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée (A et Z).
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `le-cyclotron-arronax__Q9__011`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils O(18,8).
    → à la place, l'élève commet cette erreur : Noyau fils Ne(18,10).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée (A et Z).

### Fiche `le-cyclotron-arronax__Q9__012`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Positon, symbole e(0,+1).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils O(18,8).
    → à la place, l'élève commet cette erreur : Noyau fils Ne(18,10).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée (A et Z).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `le-cyclotron-arronax__Q9__013`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée (A et Z).

### Fiche `le-cyclotron-arronax__Q9__014`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Positon, symbole e(0,+1).
    → à la place, l'élève commet cette erreur : Électron e(0,−1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils O(18,8).
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée (A et Z).
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `le-cyclotron-arronax__Q9__015`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Positon, symbole e(0,+1).
    → à la place, l'élève commet cette erreur : Électron e(0,−1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils O(18,8).
    → à la place, l'élève commet cette erreur : Noyau fils Ne(18,10).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée (A et Z).

### Fiche `le-cyclotron-arronax__Q9__016`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée (A et Z).

### Fiche `le-cyclotron-arronax__Q9__017`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée (A et Z).

---
## Exercice : Le gallate de propyle
Contexte et données : Synthèse du gallate de propyle (E310) à partir d'acide gallique et de propan-1-ol, en présence d'ions H+ (indiqués au-dessus de la flèche). Le groupe carboxyle de l'acide gallique devient un groupe ester. Mécanisme en 5 étapes : l'espèce A, formée à l'étape 4, est consommée à une étape suivante. Teneur maximale autorisée : 200 mg par kg d'aliment. M(acide gallique) = 170,1 g/mol ; M(gallate de propyle) = 212,2 g/mol ; ρ(huile d'olive) = 0,91 kg/L ; propan-1-ol en excès ; rendement 60 % ; stœchiométrie 1:1.

### Fiche `le-gallate-de-propyle__Q1__002`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme la famille « éther ».

### Fiche `le-gallate-de-propyle__Q1__003`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Cite les groupes hydroxyle du cycle (non modifiés).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `le-gallate-de-propyle__Q1__004`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme la famille « éther ».

### Fiche `le-gallate-de-propyle__Q1__005`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `le-gallate-de-propyle__Q1__006`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme la famille « éther ».

### Fiche `le-gallate-de-propyle__Q1__007`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Cite les groupes hydroxyle du cycle (non modifiés).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme la famille « éther ».

### Fiche `le-gallate-de-propyle__Q1__008`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme la famille « éther ».

### Fiche `le-gallate-de-propyle__Q1__009`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Cite les groupes hydroxyle du cycle (non modifiés).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme la famille « éther ».

### Fiche `le-gallate-de-propyle__Q1__010`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `le-gallate-de-propyle__Q1__011`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `le-gallate-de-propyle__Q1__012`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `le-gallate-de-propyle__Q1__013`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.
