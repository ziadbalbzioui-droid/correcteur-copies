# Lot 142 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_142.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Points de règlement au tennis de table
Contexte et données : Balle de 2,7 g, diamètre 40 mm ; g = 9,81 N/kg. Article 2.6.2 : la balle lancée verticalement doit s'élever d'au moins 16 cm. Article 2.1.3 : lâchée de 30 cm, la balle doit rebondir d'environ 23 cm. Balle ponctuelle M, frottements négligés, référentiel terrestre galiléen, axes Ox horizontal et Oy vertical vers le haut. Figure 2 : la chronophotographie du lancer montre un mouvement vertical vers le haut. Figure 3 : v(t) est une droite décroissante passant par A(0 ms ; 3,2 m/s) et B(300 ms ; 0,2 m/s). À t = 0, M est en O avec la vitesse v0. Programme python 1, ligne 6 : v_0 = np.sqrt(2*g*h_max) ; python 2, ligne 8 à compléter : v_ini = … (en km/h). Figure 6 (chute depuis 30 cm puis rebond à t = 0,24 s) : pendant la chute, les ronds (⚫) croissent depuis 0, les triangles (▲) décroissent et les carrés (■) restent constants. Après le rebond : t = 0,27 s : Ec = 5,4 mJ, Epp = 1,3 mJ ; t = 0,29 s : Ec = 4,5 mJ, Epp = 2,2 mJ ; t = 0,32 s : Ec = Epp = 3,4 mJ. Cinémomètre Doppler placé face au joueur : f0 = 24,125 GHz ; |Δf| = 2·f0·v/c ; mesure |Δf| = 4 470 Hz ; record du monde du smash : 112,5 km/h.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__014`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__015`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Divise par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__016`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Divise par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__017`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Divise par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q12__002`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ⚫ = Ec (vitesse croissante depuis 0).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ■ = Em (constante).
    → à la place, l'élève commet cette erreur : Associe sans justifier.

### Fiche `points-de-reglement-au-tennis-de-table__Q12__003`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ⚫ = Ec (vitesse croissante depuis 0).
    → à la place, l'élève commet cette erreur : Inverse Ec et Epp.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ■ = Em (constante).
    → à la place, l'élève commet cette erreur : Associe sans justifier.

### Fiche `points-de-reglement-au-tennis-de-table__Q12__004`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ▲ = Epp (altitude décroissante).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q12__005`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ▲ = Epp (altitude décroissante).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q12__006`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ▲ = Epp (altitude décroissante).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q12__007`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q12__008`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q12__009`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ■ = Em (constante).
    → à la place, l'élève commet cette erreur : Associe sans justifier.

### Fiche `points-de-reglement-au-tennis-de-table__Q12__010`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ⚫ = Ec (vitesse croissante depuis 0).
    → à la place, l'élève commet cette erreur : Inverse Ec et Epp.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ▲ = Epp (altitude décroissante).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q12__011`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q12__012`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ⚫ = Ec (vitesse croissante depuis 0).
    → à la place, l'élève commet cette erreur : Inverse Ec et Epp.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ■ = Em (constante).
    → à la place, l'élève commet cette erreur : Associe sans justifier.

### Fiche `points-de-reglement-au-tennis-de-table__Q12__013`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ▲ = Epp (altitude décroissante).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ■ = Em (constante).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `points-de-reglement-au-tennis-de-table__Q12__014`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ⚫ = Ec (vitesse croissante depuis 0).
    → à la place, l'élève commet cette erreur : Inverse Ec et Epp.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ■ = Em (constante).
    → à la place, l'élève commet cette erreur : Associe sans justifier.

### Fiche `points-de-reglement-au-tennis-de-table__Q12__015`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q12__016`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ⚫ = Ec (vitesse croissante depuis 0).
    → à la place, l'élève commet cette erreur : Inverse Ec et Epp.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ▲ = Epp (altitude décroissante).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q12__017`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ▲ = Epp (altitude décroissante).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q13__002`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__003`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__004`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__005`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation vérifiée.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__006`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation vérifiée.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__007`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__008`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__009`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relevé de plusieurs couples (Ec, Epp).
    → à la place, l'élève commet cette erreur : Un seul point utilisé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
    → à la place, l'élève commet cette erreur : Calcule Ec − Epp.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation vérifiée.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__010`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relevé de plusieurs couples (Ec, Epp).
    → à la place, l'élève commet cette erreur : Un seul point utilisé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
    → à la place, l'élève commet cette erreur : Calcule Ec − Epp.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__011`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relevé de plusieurs couples (Ec, Epp).
    → à la place, l'élève commet cette erreur : Un seul point utilisé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
    → à la place, l'élève commet cette erreur : Calcule Ec − Epp.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation vérifiée.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__012`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__013`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__014`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation vérifiée.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__015`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation vérifiée.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__016`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relevé de plusieurs couples (Ec, Epp).
    → à la place, l'élève commet cette erreur : Un seul point utilisé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__017`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relevé de plusieurs couples (Ec, Epp).
    → à la place, l'élève commet cette erreur : Un seul point utilisé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
    → à la place, l'élève commet cette erreur : Calcule Ec − Epp.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation vérifiée.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__002`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' = Em/(m·g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 23 cm du règlement.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__003`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' = Em/(m·g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 23 cm du règlement.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__004`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, Ec = 0 et Em = Epp.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' ≈ 25 cm (masse en kg, mJ en J).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 23 cm du règlement.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__005`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' = Em/(m·g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 23 cm du règlement.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__006`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, Ec = 0 et Em = Epp.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' = Em/(m·g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 23 cm du règlement.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__007`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 23 cm du règlement.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__008`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' ≈ 25 cm (masse en kg, mJ en J).
    → à la place, l'élève commet cette erreur : Masse en g (h' = 0,25 mm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 23 cm du règlement.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__009`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, Ec = 0 et Em = Epp.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' ≈ 25 cm (masse en kg, mJ en J).
    → à la place, l'élève commet cette erreur : Masse en g (h' = 0,25 mm).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 23 cm du règlement.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__010`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' ≈ 25 cm (masse en kg, mJ en J).
    → à la place, l'élève commet cette erreur : Masse en g (h' = 0,25 mm).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 23 cm du règlement.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__011`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 23 cm du règlement.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__012`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 23 cm du règlement.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__013`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' = Em/(m·g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 23 cm du règlement.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__014`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, Ec = 0 et Em = Epp.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' ≈ 25 cm (masse en kg, mJ en J).
    → à la place, l'élève commet cette erreur : Masse en g (h' = 0,25 mm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 23 cm du règlement.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__015`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, Ec = 0 et Em = Epp.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' ≈ 25 cm (masse en kg, mJ en J).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 23 cm du règlement.
    → à la place, l'élève commet cette erreur : Pas de comparaison.
