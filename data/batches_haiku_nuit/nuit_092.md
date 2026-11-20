# Lot 092 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_092.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `le-cyclotron-arronax__Q4__010`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q4__011`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de ax.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale x(0) = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-cyclotron-arronax__Q4__012`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q4__013`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q4__014`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de ax.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale vx(0) = 0.
    → à la place, l'élève commet cette erreur : Ignore les constantes d'intégration.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx.
    → à la place, l'élève commet cette erreur : Oublie le facteur ½.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale x(0) = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `le-cyclotron-arronax__Q4__015`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q4__016`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q4__017`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q5__002`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination de tS tel que x(tS) = d.
    → à la place, l'élève commet cette erreur : Prend tS = d/v sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie = √(2eU/m).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__003`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__004`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination de tS tel que x(tS) = d.
    → à la place, l'élève commet cette erreur : Prend tS = d/v sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie ≈ 3,5×10^6 m/s.
    → à la place, l'élève commet cette erreur : Oublie la racine (≈ 1,2×10^13).

### Fiche `le-cyclotron-arronax__Q5__005`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__006`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination de tS tel que x(tS) = d.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie = √(2eU/m).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__007`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination de tS tel que x(tS) = d.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie = √(2eU/m).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__008`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination de tS tel que x(tS) = d.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie = √(2eU/m).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie ≈ 3,5×10^6 m/s.
    → à la place, l'élève commet cette erreur : Oublie la racine (≈ 1,2×10^13).

### Fiche `le-cyclotron-arronax__Q5__009`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__010`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__011`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__012`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie = √(2eU/m).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie ≈ 3,5×10^6 m/s.
    → à la place, l'élève commet cette erreur : Oublie la racine (≈ 1,2×10^13).

### Fiche `le-cyclotron-arronax__Q5__013`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination de tS tel que x(tS) = d.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie = √(2eU/m).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__014`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__015`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Théorème de l'énergie cinétique : ½mv² = eU.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__016`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__017`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination de tS tel que x(tS) = d.
    → à la place, l'élève commet cette erreur : Prend tS = d/v sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q6__002`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = ½·m·v².
    → à la place, l'élève commet cette erreur : Ec = m·v² (oubli du ½).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur ≈ 1,0×10^−14 J.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-cyclotron-arronax__Q6__003`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = ½·m·v².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__004`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Ec = e·U = 1,6×10^−19×65×10^3.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = ½·m·v².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__005`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = ½·m·v².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__006`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = ½·m·v².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__007`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = ½·m·v².
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__008`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = ½·m·v².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__009`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = ½·m·v².
    → à la place, l'élève commet cette erreur : Ec = m·v² (oubli du ½).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur ≈ 1,0×10^−14 J.
    → à la place, l'élève commet cette erreur : Oublie le carré de v.

### Fiche `le-cyclotron-arronax__Q6__010`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = ½·m·v².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__011`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = ½·m·v².
    → à la place, l'élève commet cette erreur : Ec = m·v² (oubli du ½).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur ≈ 1,0×10^−14 J.
    → à la place, l'élève commet cette erreur : Oublie le carré de v.

### Fiche `le-cyclotron-arronax__Q6__012`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = ½·m·v².
    → à la place, l'élève commet cette erreur : Ec = m·v² (oubli du ½).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur ≈ 1,0×10^−14 J.
    → à la place, l'élève commet cette erreur : Oublie le carré de v.

### Fiche `le-cyclotron-arronax__Q6__013`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = ½·m·v².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__014`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = ½·m·v².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__015`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = ½·m·v².
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__016`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ec = ½·m·v².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q6__017`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = ½·m·v².
    → à la place, l'élève commet cette erreur : Ec = m·v² (oubli du ½).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur ≈ 1,0×10^−14 J.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-cyclotron-arronax__Q7__002`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
    → à la place, l'élève commet cette erreur : Oublie les deux passages par tour (1 120 tours).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N = 560 tours.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-cyclotron-arronax__Q7__003`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^6 du MeV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nombre de passages = Ec,S / Ec par passage.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux passages par tour.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N = 560 tours.

### Fiche `le-cyclotron-arronax__Q7__004`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^6 du MeV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux passages par tour.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N = 560 tours.

### Fiche `le-cyclotron-arronax__Q7__005`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion 70 MeV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nombre de passages = Ec,S / Ec par passage.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N = 560 tours.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-cyclotron-arronax__Q7__006`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion 70 MeV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nombre de passages = Ec,S / Ec par passage.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux passages par tour.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N = 560 tours.

### Fiche `le-cyclotron-arronax__Q7__007`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion 70 MeV → J.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
    → à la place, l'élève commet cette erreur : Oublie les deux passages par tour (1 120 tours).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N = 560 tours.

### Fiche `le-cyclotron-arronax__Q7__008`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^6 du MeV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nombre de passages = Ec,S / Ec par passage.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N = 560 tours.

### Fiche `le-cyclotron-arronax__Q7__009`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N = 560 tours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-cyclotron-arronax__Q7__010`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^6 du MeV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux passages par tour.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N = 560 tours.

### Fiche `le-cyclotron-arronax__Q7__011`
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
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
