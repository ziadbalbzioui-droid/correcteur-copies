# Lot 160 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_160.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Traitement de surface d'une pièce de jeu d'échecs
Contexte et données : Anodisation de l'aluminium en alumine Al2O3 dans un bain d'acide sulfurique. Acide sulfurique commercial : M = 98,1 g/mol, densité 1,83, titre massique 98 %, pictogramme « corrosif ». M(Al2O3) = 102 g/mol ; ρeau = 1,0 kg/L ; couples Al2O3/Al, H+/H2, O2/H2O ; F = 96 500 C/mol ; anode = électrode siège d'une oxydation, cathode = siège d'une réduction. La pièce est l'anode, la cathode est en graphite. Électrolyse : 40 min à I = 0,55 A. Coloration possible si l'épaisseur d'alumine est d'au moins 15 µm ; ρalumine = 3,97 g/cm³ ; masse théorique d'alumine 0,23 g ; surface de la pièce 25 cm² ; épaisseur réelle ≈ 19 µm.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__002`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__003`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__004`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forcée.
    → à la place, l'élève commet cette erreur : Répond spontanée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__005`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forcée.
    → à la place, l'élève commet cette erreur : Répond spontanée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__006`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__007`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__008`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__009`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Forcée.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__010`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__011`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__012`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__013`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__014`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__015`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__016`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q3__017`
Question Q3 (0,25 pt) : Une électrolyse est-elle une transformation spontanée ou forcée ?
Corrigé (pour toi seulement) : Forcée : le générateur impose la circulation des électrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Forcée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__002`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation, donc anode.
    → à la place, l'élève commet cette erreur : Parle de réduction.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__003`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__004`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__005`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__006`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation, donc anode.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__007`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__008`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__009`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation, donc anode.
    → à la place, l'élève commet cette erreur : Parle de réduction.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__010`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__011`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__012`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation, donc anode.
    → à la place, l'élève commet cette erreur : Parle de réduction.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__013`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation, donc anode.
    → à la place, l'élève commet cette erreur : Parle de réduction.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__014`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__015`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée.
    → à la place, l'élève commet cette erreur : Nombre d'électrons faux (3e−).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__016`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée.
    → à la place, l'élève commet cette erreur : Nombre d'électrons faux (3e−).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q4__017`
Question Q4 (0,5 pt) : Écrire la demi-équation de transformation de l'aluminium en alumine et justifier que la pièce est l'anode.
Corrigé (pour toi seulement) : 2Al + 3H2O = Al2O3 + 6H+ + 6e− : oxydation, qui a lieu à l'anode.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équation équilibrée.
    → à la place, l'élève commet cette erreur : Nombre d'électrons faux (3e−).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation, donc anode.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__002`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__003`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gaz formé : H2.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__004`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.
    → à la place, l'élève commet cette erreur : Dit que le gaz est du dioxygène.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__005`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gaz formé : H2.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__006`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__007`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gaz formé : H2.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__008`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Utilise le couple O2/H2O (oxydation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__009`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Utilise le couple O2/H2O (oxydation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gaz formé : H2.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__010`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Utilise le couple O2/H2O (oxydation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.
    → à la place, l'élève commet cette erreur : Dit que le gaz est du dioxygène.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__011`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gaz formé : H2.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__012`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gaz formé : H2.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__013`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__014`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__015`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.
    → à la place, l'élève commet cette erreur : Dit que le gaz est du dioxygène.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__016`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2H+ + 2e− = H2.
    → à la place, l'élève commet cette erreur : Utilise le couple O2/H2O (oxydation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.
    → à la place, l'élève commet cette erreur : Dit que le gaz est du dioxygène.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q5__017`
Question Q5 (0,5 pt) : Écrire la demi-équation de réduction de l'eau et justifier le dégagement gazeux à la cathode.
Corrigé (pour toi seulement) : 2H+ + 2e− = H2 : formation de dihydrogène gazeux.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2H+ + 2e− = H2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gaz formé : H2.
    → à la place, l'élève commet cette erreur : Dit que le gaz est du dioxygène.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__002`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__003`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec le facteur 3 et simplification.
    → à la place, l'élève commet cette erreur : Additionne sans égaliser les électrons.
