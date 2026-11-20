# Lot 089 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_089.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La yaourtière
Contexte et données : Système {S} : yaourtière avec 7 pots (700 mL de lait, 2 g de ferments). Chauffage de 8 h : étape A (de 20 °C à 43 °C, durée ΔtA) puis étape B (maintien à 43 °C). Données : 1 kWh = 3 600 kJ ; PA = 150 W ; PB = 20 W ; C = 4,0×10^3 J/K ; θfab = 43 °C ; θamb = 20 °C ; 85 % de l'énergie électrique est transférée au système pendant A. Coûts : 1 kWh = 0,20 € ; 1 L de lait = 1,05 € ; 2 g de ferments = 0,64 € ; 1 yaourt du commerce = 0,35 €. Partie 2 : pot {P} placé au réfrigérateur. Φ = h·S·(θ − θréfri) avec h = 10 W·m^−2·K^−1, S = 0,019 m² ; m = 0,19 kg ; θréfri = 4,0 °C ; θ0 = 30 °C ; cY = 2,5×10^3 J·kg^−1·K^−1. Modèle : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec τ = m·cY/(h·S).

### Fiche `la-yaourtiere__Q9__004`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__005`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__006`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__007`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__008`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__009`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__010`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__011`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__012`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__013`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).
    → à la place, l'élève commet cette erreur : Calcule τ = h·S/(m·cY).

### Fiche `la-yaourtiere__Q9__014`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-yaourtiere__Q9__015`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

### Fiche `la-yaourtiere__Q9__016`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).
    → à la place, l'élève commet cette erreur : Compare sans commenter.

### Fiche `la-yaourtiere__Q9__017`
Question Q9 (0,25 pt) : Comparer τ à Δt0. Commenter.
Corrigé (pour toi seulement) : τ = m·cY/(h·S) = 0,19×2,5×10^3/(10×0,019) = 2,5×10^3 s ≈ Δt0. Mais l'équilibre n'est atteint qu'après environ 5τ ≈ 1,25×10^4 s : le refroidissement réel est bien plus long que Δt0, car le flux diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 2,5×10^3 s ≈ Δt0, avec un commentaire (équilibre à environ 5τ / flux décroissant).

---
## Exercice : Le cyclotron Arronax
Contexte et données : Cyclotron : ions H− accélérés entre deux plaques (zone accélératrice), émis en O sans vitesse initiale, axe Ox orienté dans le sens du mouvement. Données : m = 1,67×10^−27 kg ; q = −e = −1,6×10^−19 C ; d = 5,0 mm ; U = 65 kV ; E = U/d ; 1 eV = 1,60×10^−19 J ; g = 9,81 N/kg. À chaque passage entre les plaques, gain d'énergie cinétique 1,0×10^−14 J ; deux passages par tour ; énergie cinétique de sortie 70 MeV. Partie 2 : O (Z = 8), F (Z = 9) ; E = h·c/λ, h = 6,63×10^−34 J·s ; protons H(1,1) sur cible d'oxygène 18, avec production d'un neutron. Le fluor 18 se désintègre par radioactivité β+, photons d'énergie moyenne 511 keV ; domaine gamma pour λ < 10^−11 m environ. Examen : injection, 1 h d'attente, 30 min de clichés, sortie à 2 h. dN/dt = −λN ; t1/2 = ln2/λ. Lectures graphiques : t1/2 ≈ 6 500 s ; à t = 5 400 s, il reste 57 % des noyaux.

### Fiche `le-cyclotron-arronax__Q10__002`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = h·c/E avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^3 du keV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine gamma, d'où la gamma-caméra.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__003`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = h·c/E avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__004`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (m ou pm) et chiffres significatifs cohérents.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `le-cyclotron-arronax__Q10__005`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = h·c/E avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^3 du keV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__006`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine gamma, d'où la gamma-caméra.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__007`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = h·c/E avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 2,4×10^−12 m.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine gamma, d'où la gamma-caméra.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__008`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__009`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 2,4×10^−12 m.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (m ou pm) et chiffres significatifs cohérents.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `le-cyclotron-arronax__Q10__010`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 2,4×10^−12 m.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine gamma, d'où la gamma-caméra.
    → à la place, l'élève commet cette erreur : Annonce le domaine des rayons X ou UV.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (m ou pm) et chiffres significatifs cohérents.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `le-cyclotron-arronax__Q10__011`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__012`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__013`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 2,4×10^−12 m.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine gamma, d'où la gamma-caméra.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (m ou pm) et chiffres significatifs cohérents.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `le-cyclotron-arronax__Q10__014`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = h·c/E avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q10__015`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 2,4×10^−12 m.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine gamma, d'où la gamma-caméra.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (m ou pm) et chiffres significatifs cohérents.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `le-cyclotron-arronax__Q10__016`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = h·c/E avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^3 du keV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ ≈ 2,4×10^−12 m.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (m ou pm) et chiffres significatifs cohérents.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `le-cyclotron-arronax__Q10__017`
Question Q10 (1 pt) : Calculer la longueur d'onde associée à un photon de 511 keV ; justifier l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : λ = h·c/E = 6,63×10^−34×3,00×10^8/(511×10^3×1,60×10^−19) ≈ 2,43×10^−12 m : domaine des rayons gamma.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = h·c/E avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 2,4×10^−12 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine gamma, d'où la gamma-caméra.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (m ou pm) et chiffres significatifs cohérents.

### Fiche `le-cyclotron-arronax__Q11__002`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-cyclotron-arronax__Q11__003`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `le-cyclotron-arronax__Q11__004`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : On retrouve l'équation différentielle.

### Fiche `le-cyclotron-arronax__Q11__005`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `le-cyclotron-arronax__Q11__006`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : On retrouve l'équation différentielle.

### Fiche `le-cyclotron-arronax__Q11__007`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : On retrouve l'équation différentielle.

### Fiche `le-cyclotron-arronax__Q11__008`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.

### Fiche `le-cyclotron-arronax__Q11__009`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `le-cyclotron-arronax__Q11__010`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : On retrouve l'équation différentielle.

### Fiche `le-cyclotron-arronax__Q11__011`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : On retrouve l'équation différentielle.

### Fiche `le-cyclotron-arronax__Q11__012`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : On retrouve l'équation différentielle.

### Fiche `le-cyclotron-arronax__Q11__013`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `le-cyclotron-arronax__Q11__014`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `le-cyclotron-arronax__Q11__015`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : On retrouve l'équation différentielle.

### Fiche `le-cyclotron-arronax__Q11__016`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : On retrouve l'équation différentielle.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `le-cyclotron-arronax__Q11__017`
Question Q11 (0,5 pt) : Montrer que N(t) = N0·e^(−λt) est solution de dN/dt = −λN.
Corrigé (pour toi seulement) : dN/dt = N0·(−λ)·e^(−λt) = −λ·N(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée correcte.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : On retrouve l'équation différentielle.

### Fiche `le-cyclotron-arronax__Q12__002`
Question Q12 (0,75 pt) : Définir puis déterminer graphiquement t1/2 du fluor 18.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux initialement présents se sont désintégrés (N = N0/2, soit 50 %). Lecture : t1/2 ≈ 6 500 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : lecture de l'abscisse pour N/N0 = 50 %.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 6 500 s.

### Fiche `le-cyclotron-arronax__Q12__003`
Question Q12 (0,75 pt) : Définir puis déterminer graphiquement t1/2 du fluor 18.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux initialement présents se sont désintégrés (N = N0/2, soit 50 %). Lecture : t1/2 ≈ 6 500 s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
    → à la place, l'élève commet cette erreur : « Moitié du temps de vie ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : lecture de l'abscisse pour N/N0 = 50 %.
    → à la place, l'élève commet cette erreur : Lit l'abscisse pour 37 % (confusion avec τ).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 6 500 s.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `le-cyclotron-arronax__Q12__004`
Question Q12 (0,75 pt) : Définir puis déterminer graphiquement t1/2 du fluor 18.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux initialement présents se sont désintégrés (N = N0/2, soit 50 %). Lecture : t1/2 ≈ 6 500 s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : lecture de l'abscisse pour N/N0 = 50 %.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 6 500 s.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `le-cyclotron-arronax__Q12__005`
Question Q12 (0,75 pt) : Définir puis déterminer graphiquement t1/2 du fluor 18.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux initialement présents se sont désintégrés (N = N0/2, soit 50 %). Lecture : t1/2 ≈ 6 500 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
    → à la place, l'élève commet cette erreur : « Moitié du temps de vie ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : lecture de l'abscisse pour N/N0 = 50 %.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t1/2 ≈ 6 500 s.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
