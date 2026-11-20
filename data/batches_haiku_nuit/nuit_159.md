# Lot 159 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_159.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Slam dunk au golf
Contexte et données : Radar placé derrière la joueuse : fE = 21,125 GHz ; |Δf| = 2·fE·v/c ; mesure |Δf| = 4 225 Hz. c = 3,00×10^8 m/s ; g = 9,81 m/s². Balle de masse m = 46 g, centre de masse G à h = 3,0 cm du sol, à d = 1,5×10^2 m du trou ; vitesse initiale v0 faisant l'angle α avec Ox ; frottements et rotation négligés ; référentiel terrestre galiléen, repère (O, i, j) avec j vers le haut. Slam dunk : la balle tombe directement dans le trou (y(d) = 0). Joueuse amateure : α = 39°, v0 = 30 m/s.

### Fiche `slam-dunk-au-golf__Q7__016`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : y(d) = 0 (ou portée = d).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h en m (0,030) et d = 150 m.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calculatrice en degrés.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : y(150) ≈ −82 m (ou portée ≈ 90 m).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Slam dunk raté.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `slam-dunk-au-golf__Q7__017`
Question Q7 (1,5 pt) : Indiquer si la joueuse réussit un slam dunk avec α = 39° et v0 = 30 m/s. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut y(d) = 0. y(150) = −9,81×150²/(2×30²×cos²39°) + 150×tan 39° + 0,030 ≈ −82 m ≠ 0 : la balle touche le sol avant le trou (portée ≈ 90 m < 150 m), slam dunk raté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : y(d) = 0 (ou portée = d).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h en m (0,030) et d = 150 m.
    → à la place, l'élève commet cette erreur : h = 3,0 m.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : y(150) ≈ −82 m (ou portée ≈ 90 m).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation : la balle tombe avant le trou.
    → à la place, l'élève commet cette erreur : Interprète y négatif comme « la balle passe au-dessus ».
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Slam dunk raté.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

---
## Exercice : Traitement de surface d'une pièce de jeu d'échecs
Contexte et données : Anodisation de l'aluminium en alumine Al2O3 dans un bain d'acide sulfurique. Acide sulfurique commercial : M = 98,1 g/mol, densité 1,83, titre massique 98 %, pictogramme « corrosif ». M(Al2O3) = 102 g/mol ; ρeau = 1,0 kg/L ; couples Al2O3/Al, H+/H2, O2/H2O ; F = 96 500 C/mol ; anode = électrode siège d'une oxydation, cathode = siège d'une réduction. La pièce est l'anode, la cathode est en graphite. Électrolyse : 40 min à I = 0,55 A. Coloration possible si l'épaisseur d'alumine est d'au moins 15 µm ; ρalumine = 3,97 g/cm³ ; masse théorique d'alumine 0,23 g ; surface de la pièce 25 cm² ; épaisseur réelle ≈ 19 µm.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__002`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 83 %.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__003`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__004`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__005`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__006`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__007`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__008`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__009`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__010`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 83 %.
    → à la place, l'élève commet cette erreur : Calcule 23/19 = 121 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__011`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__012`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__013`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__014`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 83 %.
    → à la place, l'élève commet cette erreur : Calcule 23/19 = 121 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__015`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__016`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 83 %.
    → à la place, l'élève commet cette erreur : Calcule 23/19 = 121 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q10__017`
Question Q10 (0,25 pt) : L'épaisseur réelle est d'environ 19 µm : calculer le rendement réel.
Corrigé (pour toi seulement) : Masse proportionnelle à l'épaisseur : ρ = 19/23 ≈ 83 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 83 %.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__002`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Corrosif, donc gants, lunettes et blouse.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__003`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Corrosif, donc gants, lunettes et blouse.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__004`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Corrosif, donc gants, lunettes et blouse.
    → à la place, l'élève commet cette erreur : Parle de produit inflammable.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__005`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Corrosif, donc gants, lunettes et blouse.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__006`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Corrosif, donc gants, lunettes et blouse.
    → à la place, l'élève commet cette erreur : Parle de produit inflammable.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__007`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Corrosif, donc gants, lunettes et blouse.
    → à la place, l'élève commet cette erreur : Parle de produit inflammable.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__008`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Corrosif, donc gants, lunettes et blouse.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__009`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Corrosif, donc gants, lunettes et blouse.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__010`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Corrosif, donc gants, lunettes et blouse.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__011`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Corrosif, donc gants, lunettes et blouse.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__012`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Corrosif, donc gants, lunettes et blouse.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__013`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Corrosif, donc gants, lunettes et blouse.
    → à la place, l'élève commet cette erreur : Parle de produit inflammable.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__014`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Corrosif, donc gants, lunettes et blouse.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__015`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Corrosif, donc gants, lunettes et blouse.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__016`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Corrosif, donc gants, lunettes et blouse.
    → à la place, l'élève commet cette erreur : Parle de produit inflammable.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q1__017`
Question Q1 (0,25 pt) : Préciser, en justifiant, les précautions de manipulation de l'acide sulfurique.
Corrigé (pour toi seulement) : Produit corrosif : blouse, gants, lunettes, manipulation sous hotte.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Corrosif, donc gants, lunettes et blouse.
    → à la place, l'élève commet cette erreur : Parle de produit inflammable.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__002`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du titre : ≈ 92 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__003`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du titre : ≈ 92 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__004`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse d'acide pur 90 g.
    → à la place, l'élève commet cette erreur : Utilise la densité à la place du titre massique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du titre : ≈ 92 g.
    → à la place, l'élève commet cette erreur : Multiplie par 0,98 (88 g).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__005`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du titre : ≈ 92 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__006`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du titre : ≈ 92 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__007`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse d'acide pur 90 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du titre : ≈ 92 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__008`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du titre : ≈ 92 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__009`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse d'acide pur 90 g.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du titre : ≈ 92 g.
    → à la place, l'élève commet cette erreur : Multiplie par 0,98 (88 g).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__010`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du titre : ≈ 92 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__011`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du titre : ≈ 92 g.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__012`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du titre : ≈ 92 g.
    → à la place, l'élève commet cette erreur : Multiplie par 0,98 (88 g).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__013`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse d'acide pur 90 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du titre : ≈ 92 g.
    → à la place, l'élève commet cette erreur : Multiplie par 0,98 (88 g).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__014`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse d'acide pur 90 g.
    → à la place, l'élève commet cette erreur : Utilise la densité à la place du titre massique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du titre : ≈ 92 g.
    → à la place, l'élève commet cette erreur : Multiplie par 0,98 (88 g).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__015`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Masse d'acide pur 90 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du titre : ≈ 92 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__016`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse d'acide pur 90 g.
    → à la place, l'élève commet cette erreur : Utilise la densité à la place du titre massique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du titre : ≈ 92 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q2__017`
Question Q2 (0,5 pt) : Déterminer la masse d'acide sulfurique commercial à peser pour préparer 500 mL à 180 g/L.
Corrigé (pour toi seulement) : m(acide pur) = 180×0,500 = 90 g ; commercial à 98 % : m = 90/0,98 ≈ 92 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse d'acide pur 90 g.
    → à la place, l'élève commet cette erreur : Utilise la densité à la place du titre massique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Prise en compte du titre : ≈ 92 g.
    → à la place, l'élève commet cette erreur : Multiplie par 0,98 (88 g).
