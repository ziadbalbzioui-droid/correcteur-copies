# Lot 077 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_077.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La physique au service du vigneron
Contexte et données : Partie 1, capteur de niveau capacitif : une tige conductrice isolée trempe dans le jus conducteur et forme un condensateur plan. Montage de laboratoire : feuille d'aluminium de largeur ℓ = 41 cm, isolant d'épaisseur e = 80 µm, contact avec le liquide sur une hauteur h. SC = h·ℓ ; C = ε·SC/e. Circuit de charge : E = 5,0 V, R = 6,0×10^6 Ω, condensateur initialement déchargé, interrupteur basculé en position 2 à t = 0. Lectures : figure 5, uC atteint 0,63×E = 3,15 V à t ≈ 0,11 s ; figure 6, droite C(h) : C = 18 nF correspond à h = 12 cm. Partie 2 : θjus = 18 °C ; θext = 22 °C ; cuve V = 2 m³, S = 9 m² ; PF = 0,127·mjus (W, kg) ; ΦP = A·S·(θext − θjus), A = 12 W·m^−2·K^−1 ; ρjus = 1 090 kg/m³ ; CJ·Δθ = (ΦP + P + PF)·Δt. Partie 3, mustimètre : poussée d'Archimède πA = ρ·V·g ; m0 = 55 g ; tube large immergé V0 = 49 mL ; tube fin de section ST = 5×10^−5 m², hauteur immergée hT ; plage de mesure hT de 1 cm à 14 cm.

### Fiche `la-physique-au-service-du-vigneron__Q8__012`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Divise par 0,127.

### Fiche `la-physique-au-service-du-vigneron__Q8__013`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Divise par 0,127.

### Fiche `la-physique-au-service-du-vigneron__Q8__014`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PF ≈ 277 W.

### Fiche `la-physique-au-service-du-vigneron__Q8__015`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PF ≈ 277 W.

### Fiche `la-physique-au-service-du-vigneron__Q8__016`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PF ≈ 277 W.

### Fiche `la-physique-au-service-du-vigneron__Q8__017`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PF ≈ 277 W.

### Fiche `la-physique-au-service-du-vigneron__Q9__002`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = −ΦP − PF.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P ≈ −7×10^2 W.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Aucune interprétation du signe.

### Fiche `la-physique-au-service-du-vigneron__Q9__003`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P ≈ −7×10^2 W.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Aucune interprétation du signe.

### Fiche `la-physique-au-service-du-vigneron__Q9__004`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : P = ΦP + PF (signe positif, l'échangeur « chauffe »).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P ≈ −7×10^2 W.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-physique-au-service-du-vigneron__Q9__005`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = −ΦP − PF.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P ≈ −7×10^2 W.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe : l'échangeur refroidit le jus.

### Fiche `la-physique-au-service-du-vigneron__Q9__006`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : P = ΦP + PF (signe positif, l'échangeur « chauffe »).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Aucune interprétation du signe.

### Fiche `la-physique-au-service-du-vigneron__Q9__007`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Aucune interprétation du signe.

### Fiche `la-physique-au-service-du-vigneron__Q9__008`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : P = ΦP + PF (signe positif, l'échangeur « chauffe »).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `la-physique-au-service-du-vigneron__Q9__009`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.

### Fiche `la-physique-au-service-du-vigneron__Q9__010`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.

### Fiche `la-physique-au-service-du-vigneron__Q9__011`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.

### Fiche `la-physique-au-service-du-vigneron__Q9__012`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : P = ΦP − PF.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P ≈ −7×10^2 W.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Aucune interprétation du signe.

### Fiche `la-physique-au-service-du-vigneron__Q9__013`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = −ΦP − PF.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Aucune interprétation du signe.

### Fiche `la-physique-au-service-du-vigneron__Q9__014`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P ≈ −7×10^2 W.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe : l'échangeur refroidit le jus.

### Fiche `la-physique-au-service-du-vigneron__Q9__015`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : P = ΦP − PF.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P ≈ −7×10^2 W.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Aucune interprétation du signe.

### Fiche `la-physique-au-service-du-vigneron__Q9__016`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ Δθ = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = −ΦP − PF.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P ≈ −7×10^2 W.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité et chiffres significatifs.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe : l'échangeur refroidit le jus.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-physique-au-service-du-vigneron__Q9__017`
Question Q9 (1,25 pt) : Déterminer la puissance P de l'échangeur qui maintient la température du jus constante. Interpréter le signe de P.
Corrigé (pour toi seulement) : Δθ = 0 ⇒ ΦP + P + PF = 0 ⇒ P = −ΦP − PF = −432 − 277 ≈ −709 W. P < 0 : le jus cède de l'énergie à l'échangeur, qui refroidit le jus (cohérent : air plus chaud et fermentation exothermique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ Δθ = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = −ΦP − PF.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P ≈ −7×10^2 W.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité et chiffres significatifs.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe : l'échangeur refroidit le jus.

---
## Exercice : La physique s'invite sur un terrain de rugby
Contexte et données : Chandelle au rugby : ballon assimilé à un point G, référentiel terrestre galiléen, axes (Ox, Oz) avec Oz vers le haut, frottements négligés. g = 9,81 m/s² ; v0 = 20,5 m/s (l'énoncé écrit km/h par erreur ; le corrigé utilise m/s) ; h = 90 cm ; α = 70°. Le joueur récupère le ballon à t = 3,82 s. Julien Marchand sprinte à 25,7 km/h en moyenne. Programme Python : ligne 8, m = 0.440 (kg) ; ligne 9, g = 9.81 ; ligne 26, … = (vx**2 + vz**2)**(1/2) ; ligne 27, … = 0.5 * m * v**2 ; lignes 28 (Ep) et 29 (Em) à compléter, avec Ep = 0 si z = 0. Figure 3 : courbe 1 constante ; courbe 2 faible au départ, maximale au sommet ; courbe 3 élevée au départ, minimale au sommet. Le ballon est récupéré à 2,90 m d'altitude.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__002`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em constante, donc frottements non pris en compte.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__003`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em constante, donc frottements non pris en compte.
    → à la place, l'élève commet cette erreur : Dit que les frottements sont pris en compte car Ec varie.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__004`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em constante, donc frottements non pris en compte.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__005`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em constante, donc frottements non pris en compte.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__006`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em constante, donc frottements non pris en compte.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__007`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em constante, donc frottements non pris en compte.
    → à la place, l'élève commet cette erreur : Dit que les frottements sont pris en compte car Ec varie.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__008`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em constante, donc frottements non pris en compte.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__009`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em constante, donc frottements non pris en compte.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__010`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em constante, donc frottements non pris en compte.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__011`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em constante, donc frottements non pris en compte.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__012`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em constante, donc frottements non pris en compte.
    → à la place, l'élève commet cette erreur : Dit que les frottements sont pris en compte car Ec varie.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__013`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em constante, donc frottements non pris en compte.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__014`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em constante, donc frottements non pris en compte.
    → à la place, l'élève commet cette erreur : Dit que les frottements sont pris en compte car Ec varie.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__015`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em constante, donc frottements non pris en compte.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__016`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em constante, donc frottements non pris en compte.
    → à la place, l'élève commet cette erreur : Dit que les frottements sont pris en compte car Ec varie.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q10__017`
Question Q10 (0,25 pt) : Indiquer si l'hypothèse « frottements négligés » a été prise en compte dans la modélisation numérique.
Corrigé (pour toi seulement) : Oui : l'énergie mécanique est constante, donc pas de frottements dans le modèle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em constante, donc frottements non pris en compte.
    → à la place, l'élève commet cette erreur : Dit que les frottements sont pris en compte car Ec varie.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__002`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de l'énergie mécanique entre les deux états.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 19,5 m/s ≈ 70 km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__003`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de l'énergie mécanique entre les deux états.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 19,5 m/s ≈ 70 km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion en km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__004`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de l'énergie mécanique entre les deux états.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 19,5 m/s ≈ 70 km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__005`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de l'énergie mécanique entre les deux états.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(v0² + 2g(h0 − h)).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 19,5 m/s ≈ 70 km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__006`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de l'énergie mécanique entre les deux états.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 19,5 m/s ≈ 70 km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__007`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de l'énergie mécanique entre les deux états.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(v0² + 2g(h0 − h)).
    → à la place, l'élève commet cette erreur : Signe de (h0 − h) inversé (v > v0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 19,5 m/s ≈ 70 km/h.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__008`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de l'énergie mécanique entre les deux états.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 19,5 m/s ≈ 70 km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__009`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de l'énergie mécanique entre les deux états.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(v0² + 2g(h0 − h)).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 19,5 m/s ≈ 70 km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion en km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__010`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de l'énergie mécanique entre les deux états.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(v0² + 2g(h0 − h)).
    → à la place, l'élève commet cette erreur : Signe de (h0 − h) inversé (v > v0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 19,5 m/s ≈ 70 km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion en km/h.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__011`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de l'énergie mécanique entre les deux états.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(v0² + 2g(h0 − h)).
    → à la place, l'élève commet cette erreur : Signe de (h0 − h) inversé (v > v0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 19,5 m/s ≈ 70 km/h.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__012`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de l'énergie mécanique entre les deux états.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(v0² + 2g(h0 − h)).
    → à la place, l'élève commet cette erreur : Signe de (h0 − h) inversé (v > v0).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 19,5 m/s ≈ 70 km/h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q11__013`
Question Q11 (0,75 pt) : Par une étude énergétique, calculer la vitesse (en km/h) du ballon récupéré à 2,90 m. (Résolution de problème.)
Corrigé (pour toi seulement) : Conservation de Em : ½v0² + g·h0 = ½v² + g·h ⇒ v = √(v0² + 2g(h0 − h)) = √(20,5² + 2×9,81×(0,90 − 2,90)) ≈ 19,5 m/s ≈ 70 km/h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de l'énergie mécanique entre les deux états.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(v0² + 2g(h0 − h)).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 19,5 m/s ≈ 70 km/h.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
