# Lot 052 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_052.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `installation-d-un-panneau-routier__Q9__010`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 12,5 m/s ≈ 45 km/h.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (90 km/h).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 25 km/h : le panneau s'allume.

### Fiche `installation-d-un-panneau-routier__Q9__011`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 12,5 m/s ≈ 45 km/h.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (90 km/h).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 25 km/h : le panneau s'allume.

### Fiche `installation-d-un-panneau-routier__Q9__012`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 12,5 m/s ≈ 45 km/h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 25 km/h : le panneau s'allume.

### Fiche `installation-d-un-panneau-routier__Q9__013`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 25 km/h : le panneau s'allume.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.

### Fiche `installation-d-un-panneau-routier__Q9__014`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 12,5 m/s ≈ 45 km/h.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (90 km/h).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 25 km/h : le panneau s'allume.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `installation-d-un-panneau-routier__Q9__015`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 12,5 m/s ≈ 45 km/h.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (90 km/h).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 25 km/h : le panneau s'allume.

### Fiche `installation-d-un-panneau-routier__Q9__016`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 12,5 m/s ≈ 45 km/h.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (90 km/h).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 25 km/h : le panneau s'allume.

### Fiche `installation-d-un-panneau-routier__Q9__017`
Question Q9 (0,5 pt) : Déterminer si le panneau s'éclaire lors du passage du véhicule (|Δf| = 2 010 Hz).
Corrigé (pour toi seulement) : v = c·|Δf|/(2·fE) = 3,00×10^8×2 010/(2×24,125×10^9) ≈ 12,5 m/s = 45 km/h > 25 km/h : le panneau s'allume.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 12,5 m/s ≈ 45 km/h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 25 km/h : le panneau s'allume.
    → à la place, l'élève commet cette erreur : Compare des m/s à des km/h.

---
## Exercice : L'acide azélaïque dans les cosmétiques
Contexte et données : Acide azélaïque HOOC–(CH2)7–COOH : diacide faible AH2, pKa1 = 4,55, pKa2 = 5,50. Nomenclature : nonane = 9 carbones ; acide carboxylique « acide …oïque » ; préfixe di pour 2 groupes identiques. pH de la peau ≈ 4,7. Sérum annoncé à 10 % en masse : flacon de 30,0 mL dilué dans une fiole de 100,0 mL ; Va = 10,0 mL de solution diluée titrés par la soude Cb = 0,200 mol/L ; AH2 + 2HO− → A^2− + 2H2O ; VE = 17,3 mL (méthode des tangentes). dsérum = 1,03 ; ρeau = 1,00 g/mL ; M = 188,2 g/mol ; u(w) = 0,4 %.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__002`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux groupes carboxyle.
    → à la place, l'élève commet cette erreur : Identifie un groupe hydroxyle et un groupe carbonyle séparés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction acide carboxylique.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__003`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux groupes carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction acide carboxylique.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__004`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux groupes carboxyle.
    → à la place, l'élève commet cette erreur : Identifie un groupe hydroxyle et un groupe carbonyle séparés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction acide carboxylique.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__005`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux groupes carboxyle.
    → à la place, l'élève commet cette erreur : Identifie un groupe hydroxyle et un groupe carbonyle séparés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction acide carboxylique.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__006`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux groupes carboxyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction acide carboxylique.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__007`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux groupes carboxyle.
    → à la place, l'élève commet cette erreur : Identifie un groupe hydroxyle et un groupe carbonyle séparés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction acide carboxylique.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__008`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux groupes carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction acide carboxylique.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__009`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux groupes carboxyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction acide carboxylique.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__010`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux groupes carboxyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction acide carboxylique.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__011`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux groupes carboxyle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction acide carboxylique.
    → à la place, l'élève commet cette erreur : Fonction ester.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__012`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux groupes carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction acide carboxylique.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__013`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux groupes carboxyle.
    → à la place, l'élève commet cette erreur : Identifie un groupe hydroxyle et un groupe carbonyle séparés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction acide carboxylique.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__014`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux groupes carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction acide carboxylique.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__015`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux groupes carboxyle.
    → à la place, l'élève commet cette erreur : Identifie un groupe hydroxyle et un groupe carbonyle séparés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction acide carboxylique.
    → à la place, l'élève commet cette erreur : Fonction ester.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__016`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux groupes carboxyle.
    → à la place, l'élève commet cette erreur : Identifie un groupe hydroxyle et un groupe carbonyle séparés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fonction acide carboxylique.
    → à la place, l'élève commet cette erreur : Fonction ester.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q2__017`
Question Q2 (0,5 pt) : Identifier les groupes caractéristiques et nommer la fonction chimique associée.
Corrigé (pour toi seulement) : Deux groupes carboxyle (–COOH) : fonction acide carboxylique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux groupes carboxyle.
    → à la place, l'élève commet cette erreur : Identifie un groupe hydroxyle et un groupe carbonyle séparés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fonction acide carboxylique.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__002`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comptage de 9 carbones (COOH compris).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide nonanedioïque.
    → à la place, l'élève commet cette erreur : Oublie le préfixe di.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__003`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comptage de 9 carbones (COOH compris).
    → à la place, l'élève commet cette erreur : Compte 7 carbones (heptane).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide nonanedioïque.
    → à la place, l'élève commet cette erreur : Oublie le préfixe di.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__004`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comptage de 9 carbones (COOH compris).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__005`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comptage de 9 carbones (COOH compris).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__006`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comptage de 9 carbones (COOH compris).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide nonanedioïque.
    → à la place, l'élève commet cette erreur : Oublie le préfixe di.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__007`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comptage de 9 carbones (COOH compris).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__008`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comptage de 9 carbones (COOH compris).
    → à la place, l'élève commet cette erreur : Compte 7 carbones (heptane).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide nonanedioïque.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__009`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comptage de 9 carbones (COOH compris).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__010`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comptage de 9 carbones (COOH compris).
    → à la place, l'élève commet cette erreur : Compte 7 carbones (heptane).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide nonanedioïque.
    → à la place, l'élève commet cette erreur : Oublie le préfixe di.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__011`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comptage de 9 carbones (COOH compris).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__012`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comptage de 9 carbones (COOH compris).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide nonanedioïque.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__013`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comptage de 9 carbones (COOH compris).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__014`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comptage de 9 carbones (COOH compris).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__015`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comptage de 9 carbones (COOH compris).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__016`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comptage de 9 carbones (COOH compris).
    → à la place, l'élève commet cette erreur : Compte 7 carbones (heptane).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide nonanedioïque.
    → à la place, l'élève commet cette erreur : Oublie le préfixe di.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q3__017`
Question Q3 (0,5 pt) : Nommer l'acide azélaïque en nomenclature officielle.
Corrigé (pour toi seulement) : 9 carbones et deux groupes COOH : acide nonanedioïque.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comptage de 9 carbones (COOH compris).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide nonanedioïque.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__002`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 4,55 et 5,50.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__003`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 4,55 et 5,50.
    → à la place, l'élève commet cette erreur : Une seule frontière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__004`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 4,55 et 5,50.
    → à la place, l'élève commet cette erreur : Une seule frontière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__005`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 4,55 et 5,50.
    → à la place, l'élève commet cette erreur : Une seule frontière.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre AH2 / AH− / A^2−.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__006`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__007`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 4,55 et 5,50.
    → à la place, l'élève commet cette erreur : Une seule frontière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__008`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Frontières 4,55 et 5,50.
    → à la place, l'élève commet cette erreur : Une seule frontière.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__009`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__010`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `l-acide-azelaique-dans-les-cosmetiques__Q4__011`
Question Q4 (0,5 pt) : Établir le diagramme de prédominance de l'acide azélaïque.
Corrigé (pour toi seulement) : pH < 4,55 : AH2 ; 4,55 < pH < 5,50 : AH− ; pH > 5,50 : A^2−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières 4,55 et 5,50.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre AH2 / AH− / A^2−.
    → à la place, l'élève commet cette erreur : Ordre inversé.
