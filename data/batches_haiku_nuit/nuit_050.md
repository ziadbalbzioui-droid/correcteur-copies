# Lot 050 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_050.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Installation d'un panneau routier
Contexte et données : Panneau lumineux alimenté par un panneau solaire (silicium, gap Egap = 1,12 eV entre bande de valence et bande de conduction) avec batterie et radar. Données : h = 6,63×10^−34 J·s ; 1 eV = 1,60×10^−19 J ; c = 3,00×10^8 m/s ; Ps = 1 000 W/m² ; vlim = 30 km/h ; vitesse seuil d'allumage 25 km/h ; fE = 24,125 GHz ; |Δf| = 2·fE·v/c. Figure 2 : le spectre solaire au sol s'étend d'environ 300 à 2 500 nm, l'essentiel de la puissance se situe entre 400 et 1 100 nm. Panneau : Umax = 23,76 V ; Imax = 0,89 A ; rendement annoncé 12 % ; dimensions 795 × 220 mm. Véhicule qui s'approche : |Δf| = 2 010 Hz. Batterie de 4 000 mAh ; Imoyenne = 0,79 A.

### Fiche `installation-d-un-panneau-routier__Q3__006`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__007`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J.
    → à la place, l'élève commet cette erreur : Oublie de convertir les eV.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__008`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__009`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil = h·c/Egap.
    → à la place, l'élève commet cette erreur : λ = Egap/(h·c).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J.
    → à la place, l'élève commet cette erreur : Oublie de convertir les eV.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil ≈ 1,11×10^−6 m.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `installation-d-un-panneau-routier__Q3__010`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil = h·c/Egap.
    → à la place, l'élève commet cette erreur : λ = Egap/(h·c).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J.
    → à la place, l'élève commet cette erreur : Oublie de convertir les eV.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__011`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil = h·c/Egap.
    → à la place, l'élève commet cette erreur : λ = Egap/(h·c).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J.
    → à la place, l'élève commet cette erreur : Oublie de convertir les eV.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil ≈ 1,11×10^−6 m.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `installation-d-un-panneau-routier__Q3__012`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__013`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__014`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J.
    → à la place, l'élève commet cette erreur : Oublie de convertir les eV.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__015`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil = h·c/Egap.
    → à la place, l'élève commet cette erreur : λ = Egap/(h·c).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil ≈ 1,11×10^−6 m.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `installation-d-un-panneau-routier__Q3__016`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__017`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q4__002`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q4__003`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q4__004`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
    → à la place, l'élève commet cette erreur : Raisonne à l'envers : il faut λ > λseuil.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.
    → à la place, l'élève commet cette erreur : Conclut sans utiliser la figure.

### Fiche `installation-d-un-panneau-routier__Q4__005`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.
    → à la place, l'élève commet cette erreur : Conclut sans utiliser la figure.

### Fiche `installation-d-un-panneau-routier__Q4__006`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q4__007`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q4__008`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.
    → à la place, l'élève commet cette erreur : Conclut sans utiliser la figure.

### Fiche `installation-d-un-panneau-routier__Q4__009`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q4__010`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
    → à la place, l'élève commet cette erreur : Raisonne à l'envers : il faut λ > λseuil.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.
    → à la place, l'élève commet cette erreur : Conclut sans utiliser la figure.

### Fiche `installation-d-un-panneau-routier__Q4__011`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q4__012`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q4__013`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
    → à la place, l'élève commet cette erreur : Raisonne à l'envers : il faut λ > λseuil.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `installation-d-un-panneau-routier__Q4__014`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
    → à la place, l'élève commet cette erreur : Raisonne à l'envers : il faut λ > λseuil.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.
    → à la place, l'élève commet cette erreur : Conclut sans utiliser la figure.

### Fiche `installation-d-un-panneau-routier__Q4__015`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
    → à la place, l'élève commet cette erreur : Raisonne à l'envers : il faut λ > λseuil.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.
    → à la place, l'élève commet cette erreur : Conclut sans utiliser la figure.

### Fiche `installation-d-un-panneau-routier__Q4__016`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q4__017`
Question Q4 (0,5 pt) : Indiquer, à l'aide de la figure 2, si le silicium est adapté pour une cellule photovoltaïque.
Corrigé (pour toi seulement) : La majorité du rayonnement solaire a une longueur d'onde inférieure à λseuil ≈ 1 110 nm : ces photons ont assez d'énergie, le silicium est adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L'essentiel du spectre solaire est à λ < 1 110 nm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Photons suffisamment énergétiques : silicium adapté.

### Fiche `installation-d-un-panneau-routier__Q5__002`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél / Preçue (puissance utile sur puissance reçue).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `installation-d-un-panneau-routier__Q5__003`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q5__004`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél / Preçue (puissance utile sur puissance reçue).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `installation-d-un-panneau-routier__Q5__005`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél / Preçue (puissance utile sur puissance reçue).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `installation-d-un-panneau-routier__Q5__006`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q5__007`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél / Preçue (puissance utile sur puissance reçue).
    → à la place, l'élève commet cette erreur : Rapport inversé.

### Fiche `installation-d-un-panneau-routier__Q5__008`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél / Preçue (puissance utile sur puissance reçue).
    → à la place, l'élève commet cette erreur : Rapport inversé.

### Fiche `installation-d-un-panneau-routier__Q5__009`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél / Preçue (puissance utile sur puissance reçue).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `installation-d-un-panneau-routier__Q5__010`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q5__011`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q5__012`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q5__013`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q5__014`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél / Preçue (puissance utile sur puissance reçue).
    → à la place, l'élève commet cette erreur : Rapport inversé.

### Fiche `installation-d-un-panneau-routier__Q5__015`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q5__016`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q5__017`
Question Q5 (0,25 pt) : Donner l'expression littérale du rendement du panneau photovoltaïque.
Corrigé (pour toi seulement) : η = Pélectrique max / Preçue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél / Preçue (puissance utile sur puissance reçue).

### Fiche `installation-d-un-panneau-routier__Q6__002`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Inclut l'épaisseur dans la surface.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__003`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Inclut l'épaisseur dans la surface.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__004`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pél = Umax·Imax et Preçue = Ps·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__005`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__006`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %, conforme.

### Fiche `installation-d-un-panneau-routier__Q6__007`
Question Q6 (0,75 pt) : Vérifier que le rendement vaut bien la valeur annoncée par le fabricant.
Corrigé (pour toi seulement) : η = Umax·Imax/(Ps·S) = 23,76×0,89/(1 000×0,795×0,220) ≈ 0,12 = 12 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pél = Umax·Imax et Preçue = Ps·S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface en m² (0,795×0,220).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %, conforme.
