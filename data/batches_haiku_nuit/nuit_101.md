# Lot 101 — rédaction de copies d'élèves (physique-chimie, terminale)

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
6 ter. ANTI-RACCOURCIS (très important : le correcteur entraîné ne doit pas pouvoir deviner la note sur la forme) :
   - Le ton ne dépend PAS de la justesse : un élève qui se trompe est le plus souvent SÛR DE LUI. Les marques de doute
     (« je pense que », « il me semble », « ? ») sont RARES (au plus une copie sur dix) et peuvent aussi apparaître
     dans une copie juste. Ne les utilise jamais comme signal d'erreur.
   - La longueur ne dépend PAS du nombre de critères ratés : une copie fausse peut être longue et détaillée (erreur
     développée avec aplomb), une copie juste peut être très courte.
   - Quand un critère est RATÉ, préfère le plus souvent une erreur écrite et développée plutôt qu'un simple oubli.
   - Pas de formule finale creuse : ni « c'est bon », ni « voilà », ni « c'est ce qu'il fallait démontrer ».
   - Le style d'écriture indiqué dans la fiche peut ne pas correspondre au niveau (un élève soigné peut tout rater,
     un élève brouillon peut tout réussir) : respecte le style ET les critères, indépendamment l'un de l'autre.
7. Aucun commentaire méta dans la copie (pas de « erreur volontaire », pas de mention des critères ou de la fiche).
8. Justifications : une phrase courte par critère, qui cite ou résume ce que la copie contient réellement
   (élément présent pour un VALIDÉ, erreur ou manque précis pour un RATÉ). Commentaire : 1-2 phrases à l'élève.

## Sortie
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_101.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le Mölkky
Contexte et données : Bâton de masse m lancé, soumis uniquement à son poids, référentiel terrestre galiléen. Repère : Ox horizontal, Oy vertical vers le haut ; à t = 0, G est en (0 ; h), vitesse initiale v0 faisant l'angle α avec l'horizontale. Données : v0 = 4,9 m/s ; h = 0,70 m ; α = 30° ; g = 9,8 m/s². Le joueur a 41 points et doit atteindre exactement 50 ; quille 9 (9 points) à xq9 = 3,0 m, quille 1 à 4,0 m, quille 5 à 5,0 m ; quilles assimilées à des points au sol ; pas de rebond. Programme Python (figure 3) : ligne 18 Ec = 0.5*0.4*(vx[i]**2 + vy[i]**2) ; ligne 20 Ep = 0.4*9.81*y[i] ; ligne 22 « Em = » à compléter. Figure 4 : courbe A croissante au début du vol puis décroissante, courbe B décroissante au début puis croissante, courbe C constante ; la courbe de Ep s'annule à t ≈ 0,7 s.

### Fiche `le-molkky__Q4__012`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination de t et expression littérale de y(x).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q4__013`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q4__014`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination de t et expression littérale de y(x).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficients −0,27 et 0,58 retrouvés.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-molkky__Q4__015`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q4__016`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficients −0,27 et 0,58 retrouvés.
    → à la place, l'élève commet cette erreur : Calculatrice en radians (coefficients faux).

### Fiche `le-molkky__Q4__017`
Question Q4 (0,5 pt) : Montrer que y(x) = −0,27x² + 0,58x + 0,70.
Corrigé (pour toi seulement) : t = x/(v0·cos α) ⇒ y = −g·x²/(2v0²cos²α) + x·tan α + h = −9,8x²/(2×4,9²×cos²30°) + x·tan 30° + 0,70 = −0,27x² + 0,58x + 0,70.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination de t et expression littérale de y(x).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficients −0,27 et 0,58 retrouvés.

### Fiche `le-molkky__Q5__002`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il faut renverser la quille 9 seule (41 + 9 = 50).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : la quille 9 tombe, partie gagnée.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur la victoire.

### Fiche `le-molkky__Q5__003`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : la quille 9 tombe, partie gagnée.

### Fiche `le-molkky__Q5__004`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il faut renverser la quille 9 seule (41 + 9 = 50).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : la quille 9 tombe, partie gagnée.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur la victoire.

### Fiche `le-molkky__Q5__005`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Vise la quille 5 ou additionne plusieurs quilles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : la quille 9 tombe, partie gagnée.

### Fiche `le-molkky__Q5__006`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il faut renverser la quille 9 seule (41 + 9 = 50).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : la quille 9 tombe, partie gagnée.

### Fiche `le-molkky__Q5__007`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Vise la quille 5 ou additionne plusieurs quilles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(3,0) ≈ 0 m (≈ 1 cm).
    → à la place, l'élève commet cette erreur : Erreur de calcul : oublie le carré de 3,0.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : la quille 9 tombe, partie gagnée.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur la victoire.

### Fiche `le-molkky__Q5__008`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Résoudre y = 0 : x ≈ 3,0 m.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il faut renverser la quille 9 seule (41 + 9 = 50).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : la quille 9 tombe, partie gagnée.

### Fiche `le-molkky__Q5__009`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Vise la quille 5 ou additionne plusieurs quilles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(3,0) ≈ 0 m (≈ 1 cm).
    → à la place, l'élève commet cette erreur : Erreur de calcul : oublie le carré de 3,0.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : la quille 9 tombe, partie gagnée.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur la victoire.

### Fiche `le-molkky__Q5__010`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Vise la quille 5 ou additionne plusieurs quilles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(3,0) ≈ 0 m (≈ 1 cm).
    → à la place, l'élève commet cette erreur : Erreur de calcul : oublie le carré de 3,0.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : la quille 9 tombe, partie gagnée.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-molkky__Q5__011`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Vise la quille 5 ou additionne plusieurs quilles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(3,0) ≈ 0 m (≈ 1 cm).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : la quille 9 tombe, partie gagnée.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur la victoire.

### Fiche `le-molkky__Q5__012`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Vise la quille 5 ou additionne plusieurs quilles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(3,0) ≈ 0 m (≈ 1 cm).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : la quille 9 tombe, partie gagnée.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-molkky__Q5__013`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il faut renverser la quille 9 seule (41 + 9 = 50).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : la quille 9 tombe, partie gagnée.

### Fiche `le-molkky__Q5__014`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Vise la quille 5 ou additionne plusieurs quilles.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : la quille 9 tombe, partie gagnée.

### Fiche `le-molkky__Q5__015`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il faut renverser la quille 9 seule (41 + 9 = 50).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(3,0) ≈ 0 m (≈ 1 cm).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : la quille 9 tombe, partie gagnée.

### Fiche `le-molkky__Q5__016`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il faut renverser la quille 9 seule (41 + 9 = 50).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(3,0) ≈ 0 m (≈ 1 cm).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : la quille 9 tombe, partie gagnée.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-molkky__Q5__017`
Question Q5 (1 pt) : Vérifier que la partie est remportée par le joueur (41 points, il faut exactement 50). (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut faire tomber la seule quille 9 (41 + 9 = 50), placée à x = 3,0 m. y(3,0) = −0,27×9 + 0,58×3,0 + 0,70 ≈ 0,01 m : le bâton est au sol au niveau de la quille 9, il la renverse ; partie gagnée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il faut renverser la quille 9 seule (41 + 9 = 50).
    → à la place, l'élève commet cette erreur : Vise la quille 5 ou additionne plusieurs quilles.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : calculer y pour x = 3,0 m (ou x pour y = 0).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(3,0) ≈ 0 m (≈ 1 cm).
    → à la place, l'élève commet cette erreur : Erreur de calcul : oublie le carré de 3,0.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : la quille 9 tombe, partie gagnée.

### Fiche `le-molkky__Q6__002`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,4 kg.

### Fiche `le-molkky__Q6__003`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-molkky__Q6__004`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.

### Fiche `le-molkky__Q6__005`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-molkky__Q6__006`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,4 kg.

### Fiche `le-molkky__Q6__007`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification dans le code (ligne 18 ou 20).
    → à la place, l'élève commet cette erreur : Donne 0,4 kg sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.
    → à la place, l'élève commet cette erreur : Répond m = 0,5 kg.

### Fiche `le-molkky__Q6__008`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-molkky__Q6__009`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification dans le code (ligne 18 ou 20).
    → à la place, l'élève commet cette erreur : Donne 0,4 kg sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-molkky__Q6__010`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.

### Fiche `le-molkky__Q6__011`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.

### Fiche `le-molkky__Q6__012`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification dans le code (ligne 18 ou 20).
    → à la place, l'élève commet cette erreur : Donne 0,4 kg sans justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,4 kg.

### Fiche `le-molkky__Q6__013`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.
    → à la place, l'élève commet cette erreur : Répond m = 0,5 kg.

### Fiche `le-molkky__Q6__014`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification dans le code (ligne 18 ou 20).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,4 kg.

### Fiche `le-molkky__Q6__015`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-molkky__Q6__016`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,4 kg.
    → à la place, l'élève commet cette erreur : Répond m = 0,5 kg.

### Fiche `le-molkky__Q6__017`
Question Q6 (0,5 pt) : À partir de la figure 3, déterminer la masse m du bâton. Justifier.
Corrigé (pour toi seulement) : Ligne 18 : Ec = 0.5*0.4*v², à comparer avec Ec = ½·m·v² : m = 0,4 kg (même conclusion avec Ep = 0.4*9.81*y = m·g·y).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification dans le code (ligne 18 ou 20).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,4 kg.

### Fiche `le-molkky__Q7__002`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep (ou Ecl[i] + Epl[i]).

### Fiche `le-molkky__Q7__003`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-molkky__Q7__004`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).

### Fiche `le-molkky__Q7__005`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep (ou Ecl[i] + Epl[i]).

### Fiche `le-molkky__Q7__006`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `le-molkky__Q7__007`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep (ou Ecl[i] + Epl[i]).

### Fiche `le-molkky__Q7__008`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep (ou Ecl[i] + Epl[i]).

### Fiche `le-molkky__Q7__009`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `le-molkky__Q7__010`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep (ou Ecl[i] + Epl[i]).

### Fiche `le-molkky__Q7__011`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
    → à la place, l'élève commet cette erreur : Em = Ec − Ep.

### Fiche `le-molkky__Q7__012`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-molkky__Q7__013`
Question Q7 (0,5 pt) : Compléter la ligne 22 pour calculer l'énergie mécanique Em.
Corrigé (pour toi seulement) : Em = Ec + Ep
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Ep (ou Ecl[i] + Epl[i]).
