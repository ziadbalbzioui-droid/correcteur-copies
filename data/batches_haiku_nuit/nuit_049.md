# Lot 049 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_049.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `installation-d-un-panneau-routier__Q10__004`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `installation-d-un-panneau-routier__Q10__005`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `installation-d-un-panneau-routier__Q10__006`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `installation-d-un-panneau-routier__Q10__007`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `installation-d-un-panneau-routier__Q10__008`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent.

### Fiche `installation-d-un-panneau-routier__Q10__009`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `installation-d-un-panneau-routier__Q10__010`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `installation-d-un-panneau-routier__Q10__011`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent.

### Fiche `installation-d-un-panneau-routier__Q10__012`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent.

### Fiche `installation-d-un-panneau-routier__Q10__013`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.

### Fiche `installation-d-un-panneau-routier__Q10__014`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.

### Fiche `installation-d-un-panneau-routier__Q10__015`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.

### Fiche `installation-d-un-panneau-routier__Q10__016`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `installation-d-un-panneau-routier__Q10__017`
Question Q10 (0,5 pt) : Déterminer la durée maximale de clignotement possible pendant la nuit (batterie de 4 000 mAh, 0,79 A). Commenter.
Corrigé (pour toi seulement) : Q = I·Δt ⇒ Δt = 4,000 Ah/0,79 A ≈ 5,1 h. Durée largement suffisante puisque le panneau ne clignote qu'en cas d'excès de vitesse.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = Q/I ≈ 5,1 h (mAh converti en Ah).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `installation-d-un-panneau-routier__Q1__002`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__003`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__004`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__005`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__006`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absorption d'un photon d'énergie suffisante (≥ Egap).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.
    → à la place, l'élève commet cette erreur : Parle d'émission de photons par le silicium.

### Fiche `installation-d-un-panneau-routier__Q1__007`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__008`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.
    → à la place, l'élève commet cette erreur : Parle d'émission de photons par le silicium.

### Fiche `installation-d-un-panneau-routier__Q1__009`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__010`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absorption d'un photon d'énergie suffisante (≥ Egap).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.
    → à la place, l'élève commet cette erreur : Parle d'émission de photons par le silicium.

### Fiche `installation-d-un-panneau-routier__Q1__011`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.
    → à la place, l'élève commet cette erreur : Parle d'émission de photons par le silicium.

### Fiche `installation-d-un-panneau-routier__Q1__012`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absorption d'un photon d'énergie suffisante (≥ Egap).
    → à la place, l'élève commet cette erreur : Dit que c'est la chaleur du Soleil qui libère les électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__013`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__014`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__015`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__016`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Absorption d'un photon d'énergie suffisante (≥ Egap).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.

### Fiche `installation-d-un-panneau-routier__Q1__017`
Question Q1 (0,5 pt) : Décrire l'effet photoélectrique mis en jeu dans la cellule photovoltaïque.
Corrigé (pour toi seulement) : Un photon d'énergie suffisante (≥ Egap) fait passer un électron de la bande de valence à la bande de conduction ; l'électron peut alors circuler.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Absorption d'un photon d'énergie suffisante (≥ Egap).
    → à la place, l'élève commet cette erreur : Dit que c'est la chaleur du Soleil qui libère les électrons.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage de l'électron de la bande de valence à la bande de conduction, d'où le courant.
    → à la place, l'élève commet cette erreur : Parle d'émission de photons par le silicium.

### Fiche `installation-d-un-panneau-routier__Q2__002`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__003`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__004`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).
    → à la place, l'élève commet cette erreur : Cite la fibre optique.

### Fiche `installation-d-un-panneau-routier__Q2__005`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__006`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__007`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).
    → à la place, l'élève commet cette erreur : Cite le laser.

### Fiche `installation-d-un-panneau-routier__Q2__008`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).
    → à la place, l'élève commet cette erreur : Cite le laser.

### Fiche `installation-d-un-panneau-routier__Q2__009`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__010`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__011`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__012`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__013`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__014`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__015`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).

### Fiche `installation-d-un-panneau-routier__Q2__016`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).
    → à la place, l'élève commet cette erreur : Cite la fibre optique.

### Fiche `installation-d-un-panneau-routier__Q2__017`
Question Q2 (0,25 pt) : Citer une autre application de ce phénomène.
Corrigé (pour toi seulement) : Détecteurs de lumière : cellule photoélectrique d'alarme, capteur d'appareil photo, spectrophotomètre…
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Une application pertinente (capteur photo, détecteur, spectrophotomètre…).
    → à la place, l'élève commet cette erreur : Cite la fibre optique.

### Fiche `installation-d-un-panneau-routier__Q3__002`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil = h·c/Egap.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion eV → J.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil ≈ 1,11×10^−6 m.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `installation-d-un-panneau-routier__Q3__003`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil = h·c/Egap.
    → à la place, l'élève commet cette erreur : λ = Egap/(h·c).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J.
    → à la place, l'élève commet cette erreur : Oublie de convertir les eV.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil ≈ 1,11×10^−6 m.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `installation-d-un-panneau-routier__Q3__004`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil = h·c/Egap.
    → à la place, l'élève commet cette erreur : λ = Egap/(h·c).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.

### Fiche `installation-d-un-panneau-routier__Q3__005`
Question Q3 (0,75 pt) : Calculer la longueur d'onde λseuil nécessaire à l'électron pour franchir le gap (Egap = 1,12 eV).
Corrigé (pour toi seulement) : Egap = h·c/λseuil ⇒ λseuil = h·c/Egap = 6,63×10^−34×3,00×10^8/(1,12×1,60×10^−19) ≈ 1,11×10^−6 m ≈ 1 110 nm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λseuil = h·c/Egap.
    → à la place, l'élève commet cette erreur : λ = Egap/(h·c).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion eV → J.
    → à la place, l'élève commet cette erreur : Oublie de convertir les eV.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λseuil ≈ 1,11×10^−6 m.
