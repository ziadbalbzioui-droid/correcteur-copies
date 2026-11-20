# Lot 075 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_075.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-physique-au-service-du-vigneron__Q2__008`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q2__009`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Affirme sans utiliser la relation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q2__010`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = ε·h·ℓ/e.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q2__011`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q2__012`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = ε·h·ℓ/e.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C augmente avec h.
    → à la place, l'élève commet cette erreur : Conclut que C diminue.

### Fiche `la-physique-au-service-du-vigneron__Q2__013`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C augmente avec h.
    → à la place, l'élève commet cette erreur : Conclut que C diminue.

### Fiche `la-physique-au-service-du-vigneron__Q2__014`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q2__015`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q2__016`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = ε·h·ℓ/e.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C augmente avec h.
    → à la place, l'élève commet cette erreur : Conclut que C diminue.

### Fiche `la-physique-au-service-du-vigneron__Q2__017`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Affirme sans utiliser la relation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q3__002`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison et forme finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__003`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison et forme finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__004`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi des mailles uR + uC = E.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison et forme finale.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-physique-au-service-du-vigneron__Q3__005`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm uR = R·i.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison et forme finale.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__006`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison et forme finale.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `la-physique-au-service-du-vigneron__Q3__007`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison et forme finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__008`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm uR = R·i.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison et forme finale.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `la-physique-au-service-du-vigneron__Q3__009`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm uR = R·i.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison et forme finale.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__010`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi des mailles uR + uC = E.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison et forme finale.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `la-physique-au-service-du-vigneron__Q3__011`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison et forme finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__012`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi des mailles uR + uC = E.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm uR = R·i.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison et forme finale.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__013`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi des mailles uR + uC = E.
    → à la place, l'élève commet cette erreur : Écrit uR = uC + E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm uR = R·i.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : i = C·duC/dt.
    → à la place, l'élève commet cette erreur : Écrit i = C·uC.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison et forme finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__014`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm uR = R·i.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison et forme finale.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-physique-au-service-du-vigneron__Q3__015`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison et forme finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__016`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi d'Ohm uR = R·i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison et forme finale.

### Fiche `la-physique-au-service-du-vigneron__Q3__017`
Question Q3 (1 pt) : Montrer que, lors de la charge, duC/dt + uC/(RC) = E/(RC).
Corrigé (pour toi seulement) : Loi des mailles : uR + uC = E ; loi d'Ohm : uR = R·i ; i = dq/dt = C·duC/dt. Donc R·C·duC/dt + uC = E, puis division par RC.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Loi des mailles uR + uC = E.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Loi d'Ohm uR = R·i.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : i = C·duC/dt.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison et forme finale.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-physique-au-service-du-vigneron__Q4__002`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification (égalité vraie pour tout t).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale uC(0) = 0 ⇒ A = −E.

### Fiche `la-physique-au-service-du-vigneron__Q4__003`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −1/τ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `la-physique-au-service-du-vigneron__Q4__004`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification (égalité vraie pour tout t).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = E.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Prend A = E (oubli de la condition initiale).

### Fiche `la-physique-au-service-du-vigneron__Q4__005`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification (égalité vraie pour tout t).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale uC(0) = 0 ⇒ A = −E.

### Fiche `la-physique-au-service-du-vigneron__Q4__006`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −1/τ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification (égalité vraie pour tout t).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Prend A = E (oubli de la condition initiale).

### Fiche `la-physique-au-service-du-vigneron__Q4__007`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification (égalité vraie pour tout t).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale uC(0) = 0 ⇒ A = −E.

### Fiche `la-physique-au-service-du-vigneron__Q4__008`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = E.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Prend A = E (oubli de la condition initiale).

### Fiche `la-physique-au-service-du-vigneron__Q4__009`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = E.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.

### Fiche `la-physique-au-service-du-vigneron__Q4__010`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = E.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.

### Fiche `la-physique-au-service-du-vigneron__Q4__011`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −1/τ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = E.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `la-physique-au-service-du-vigneron__Q4__012`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dérivée de uC et substitution dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification (égalité vraie pour tout t).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale uC(0) = 0 ⇒ A = −E.

### Fiche `la-physique-au-service-du-vigneron__Q4__013`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Prend A = E (oubli de la condition initiale).

### Fiche `la-physique-au-service-du-vigneron__Q4__014`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −1/τ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B = E.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Prend A = E (oubli de la condition initiale).

### Fiche `la-physique-au-service-du-vigneron__Q4__015`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −1/τ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification (égalité vraie pour tout t).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Prend A = E (oubli de la condition initiale).

### Fiche `la-physique-au-service-du-vigneron__Q4__016`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = R·C.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale uC(0) = 0 ⇒ A = −E.

### Fiche `la-physique-au-service-du-vigneron__Q4__017`
Question Q4 (1,25 pt) : uC(t) = A·e^(−t/τ) + B est solution : déterminer A, B et τ en fonction de E, R et C.
Corrigé (pour toi seulement) : En injectant : −(A/τ)e^(−t/τ) + (A/RC)e^(−t/τ) + B/RC = E/RC pour tout t ⇒ τ = RC et B = E. Condition initiale uC(0) = 0 ⇒ A + E = 0 ⇒ A = −E. Donc uC = E(1 − e^(−t/RC)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée de uC et substitution dans l'équation.
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −1/τ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification (égalité vraie pour tout t).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = R·C.
    → à la place, l'élève commet cette erreur : τ = R/C.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = E.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale uC(0) = 0 ⇒ A = −E.
    → à la place, l'élève commet cette erreur : Prend A = E (oubli de la condition initiale).

### Fiche `la-physique-au-service-du-vigneron__Q5__002`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture sur la figure 6.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__003`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__004`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : τ (figure 5), puis C, puis h (figure 6).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 0,11 s.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R ≈ 18 nF.
    → à la place, l'élève commet cette erreur : Calcule C = R·τ.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : htest ≈ 12 cm.
    → à la place, l'élève commet cette erreur : Résultat sans unité.

### Fiche `la-physique-au-service-du-vigneron__Q5__005`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__006`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : τ (figure 5), puis C, puis h (figure 6).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = 0,63·E ≈ 3,15 V.
    → à la place, l'élève commet cette erreur : Utilise 37 % de E (méthode de la décharge).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 0,11 s.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : htest ≈ 12 cm.
    → à la place, l'élève commet cette erreur : Résultat sans unité.

### Fiche `la-physique-au-service-du-vigneron__Q5__007`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__008`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : τ (figure 5), puis C, puis h (figure 6).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = 0,63·E ≈ 3,15 V.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__009`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : τ (figure 5), puis C, puis h (figure 6).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = 0,63·E ≈ 3,15 V.
    → à la place, l'élève commet cette erreur : Utilise 37 % de E (méthode de la décharge).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 0,11 s.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture sur la figure 6.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : htest ≈ 12 cm.
    → à la place, l'élève commet cette erreur : Résultat sans unité.
