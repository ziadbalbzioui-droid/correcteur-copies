# Lot 114 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_114.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le trombone de Koenig
Contexte et données : Deux tubes en U (un fixe, un mobile) ; un haut-parleur émet un son de fréquence fixe, un microphone relié à un oscilloscope mesure le signal en sortie. Ondes de même amplitude, sans amortissement. Décalage nul : chemins de même longueur. Expérience 1 : tube décalé de d ; expérience 2 : tube décalé de D. Figure 4 (oscilloscope) : CH1 (GBF) de grande amplitude, CH2 (microphone) d'amplitude quasi nulle ; l'expérience 1 correspond à une opposition de phase au niveau du microphone. Quand le tube mobile est tiré de D, chaque onde du tube mobile parcourt 2D de plus. D1 = 4,35 cm (plus petit décalage donnant des interférences constructives) pour f = 4 032 Hz. Programme Python (figure 5) : les lignes 8 et 9 forment une boucle qui calcule, pour chaque couple (Dk, k) mesuré, la célérité v = 2·Dk·f/k et l'ajoute à une liste ; Vson est ensuite la moyenne de ces valeurs ; la ligne 16 doit calculer Lambda.

### Fiche `le-trombone-de-koenig__Q3__006`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le chemin est allongé de D de chaque côté du U.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = 2D.

### Fiche `le-trombone-de-koenig__Q3__007`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le chemin est allongé de D de chaque côté du U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = 2D.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-trombone-de-koenig__Q3__008`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le chemin est allongé de D de chaque côté du U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = 2D.
    → à la place, l'élève commet cette erreur : δ = D/2.

### Fiche `le-trombone-de-koenig__Q3__009`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le chemin est allongé de D de chaque côté du U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = 2D.

### Fiche `le-trombone-de-koenig__Q3__010`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le chemin est allongé de D de chaque côté du U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = 2D.
    → à la place, l'élève commet cette erreur : δ = D/2.

### Fiche `le-trombone-de-koenig__Q3__011`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le chemin est allongé de D de chaque côté du U.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = 2D.
    → à la place, l'élève commet cette erreur : δ = D.

### Fiche `le-trombone-de-koenig__Q3__012`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le chemin est allongé de D de chaque côté du U.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = 2D.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-trombone-de-koenig__Q3__013`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le chemin est allongé de D de chaque côté du U.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = 2D.

### Fiche `le-trombone-de-koenig__Q3__014`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le chemin est allongé de D de chaque côté du U.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = 2D.
    → à la place, l'élève commet cette erreur : δ = D.

### Fiche `le-trombone-de-koenig__Q3__015`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le chemin est allongé de D de chaque côté du U.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = 2D.

### Fiche `le-trombone-de-koenig__Q3__016`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le chemin est allongé de D de chaque côté du U.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = 2D.

### Fiche `le-trombone-de-koenig__Q3__017`
Question Q3 (0,5 pt) : Exprimer la différence de marche δ en fonction de D.
Corrigé (pour toi seulement) : L'onde du tube mobile parcourt 2D de plus (aller et retour dans la partie tirée) : δ = 2D.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le chemin est allongé de D de chaque côté du U.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = 2D.

### Fiche `le-trombone-de-koenig__Q4__002`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__003`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__004`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__005`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__006`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__007`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `le-trombone-de-koenig__Q4__008`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__009`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__010`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__011`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__012`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : δ = k/λ.

### Fiche `le-trombone-de-koenig__Q4__013`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__014`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__015`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : δ = k·λ.
    → à la place, l'élève commet cette erreur : δ = (k + ½)·λ (condition destructive).

### Fiche `le-trombone-de-koenig__Q4__016`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q4__017`
Question Q4 (0,5 pt) : Rappeler la relation entre δ et λ pour des interférences constructives (k entier positif).
Corrigé (pour toi seulement) : δ = k·λ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `le-trombone-de-koenig__Q5__002`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : λ = v·f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dk = k·v/(2f).

### Fiche `le-trombone-de-koenig__Q5__003`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = v/f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-trombone-de-koenig__Q5__004`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = v/f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dk = k·v/(2f).

### Fiche `le-trombone-de-koenig__Q5__005`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : λ = v·f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-trombone-de-koenig__Q5__006`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : λ = v·f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Perd le facteur 2.

### Fiche `le-trombone-de-koenig__Q5__007`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = v/f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dk = k·v/(2f).

### Fiche `le-trombone-de-koenig__Q5__008`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : λ = v·f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Perd le facteur 2.

### Fiche `le-trombone-de-koenig__Q5__009`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = v/f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-trombone-de-koenig__Q5__010`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : λ = v·f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Perd le facteur 2.

### Fiche `le-trombone-de-koenig__Q5__011`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : λ = v·f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Perd le facteur 2.

### Fiche `le-trombone-de-koenig__Q5__012`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ = v/f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `le-trombone-de-koenig__Q5__013`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : λ = v·f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dk = k·v/(2f).

### Fiche `le-trombone-de-koenig__Q5__014`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : λ = v·f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Perd le facteur 2.

### Fiche `le-trombone-de-koenig__Q5__015`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).

### Fiche `le-trombone-de-koenig__Q5__016`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
    → à la place, l'élève commet cette erreur : λ = v·f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).
    → à la place, l'élève commet cette erreur : Perd le facteur 2.

### Fiche `le-trombone-de-koenig__Q5__017`
Question Q5 (0,75 pt) : Montrer que Dk = (k/2)·(v/f).
Corrigé (pour toi seulement) : 2Dk = k·λ et λ = v/f ⇒ Dk = k·v/(2f).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité 2Dk = k·λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ = v/f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dk = k·v/(2f).

### Fiche `le-trombone-de-koenig__Q6__002`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 2·Dk·f/k avec k = 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-trombone-de-koenig__Q6__003`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.

### Fiche `le-trombone-de-koenig__Q6__004`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-trombone-de-koenig__Q6__005`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Prend k = 2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 351 m/s (D converti en m).
    → à la place, l'élève commet cette erreur : Garde D en cm (v ≈ 35 000 m/s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-trombone-de-koenig__Q6__006`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Aucun regard critique.

### Fiche `le-trombone-de-koenig__Q6__007`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 2·Dk·f/k avec k = 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Aucun regard critique.
