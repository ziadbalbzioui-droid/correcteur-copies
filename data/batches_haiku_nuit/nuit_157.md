# Lot 157 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_157.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `slam-dunk-au-golf__Q1__012`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `slam-dunk-au-golf__Q1__013`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q1__014`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `slam-dunk-au-golf__Q1__015`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Répond « effet photoélectrique ».

### Fiche `slam-dunk-au-golf__Q1__016`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q1__017`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Répond « diffraction ».

### Fiche `slam-dunk-au-golf__Q2__002`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : fE converti en Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__003`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = c·Δf/(2fE).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : fE converti en Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__004`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : fE converti en Hz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__005`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = c·Δf/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : fE converti en Hz.
    → à la place, l'élève commet cette erreur : Garde fE en GHz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__006`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : fE converti en Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__007`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : fE converti en Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__008`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : fE converti en Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__009`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = c·Δf/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : fE converti en Hz.
    → à la place, l'élève commet cette erreur : Garde fE en GHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 ≈ 30 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `slam-dunk-au-golf__Q2__010`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = c·Δf/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : fE converti en Hz.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__011`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (60 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : fE converti en Hz.
    → à la place, l'élève commet cette erreur : Garde fE en GHz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__012`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (60 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : fE converti en Hz.
    → à la place, l'élève commet cette erreur : Garde fE en GHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 ≈ 30 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `slam-dunk-au-golf__Q2__013`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : fE converti en Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q2__014`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = c·Δf/(2fE).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : fE converti en Hz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 ≈ 30 m/s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `slam-dunk-au-golf__Q2__015`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = c·Δf/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : fE converti en Hz.
    → à la place, l'élève commet cette erreur : Garde fE en GHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 ≈ 30 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `slam-dunk-au-golf__Q2__016`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (60 m/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : fE converti en Hz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v0 ≈ 30 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `slam-dunk-au-golf__Q2__017`
Question Q2 (0,75 pt) : Calculer la vitesse initiale v0 de la balle.
Corrigé (pour toi seulement) : v = c·|Δf|/(2fE) = 3,00×10^8×4 225/(2×21,125×10^9) ≈ 30,0 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = c·Δf/(2fE).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : fE converti en Hz.
    → à la place, l'élève commet cette erreur : Garde fE en GHz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v0 ≈ 30 m/s.

### Fiche `slam-dunk-au-golf__Q3__002`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `slam-dunk-au-golf__Q3__003`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `slam-dunk-au-golf__Q3__004`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, bilan des forces (poids seul).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `slam-dunk-au-golf__Q3__005`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `slam-dunk-au-golf__Q3__006`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, bilan des forces (poids seul).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `slam-dunk-au-golf__Q3__007`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, bilan des forces (poids seul).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `slam-dunk-au-golf__Q3__008`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `slam-dunk-au-golf__Q3__009`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Ajoute une force de frappe.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `slam-dunk-au-golf__Q3__010`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Ajoute une force de frappe.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : ay = +g.

### Fiche `slam-dunk-au-golf__Q3__011`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `slam-dunk-au-golf__Q3__012`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Ajoute une force de frappe.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `slam-dunk-au-golf__Q3__013`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Ajoute une force de frappe.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `slam-dunk-au-golf__Q3__014`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, bilan des forces (poids seul).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `slam-dunk-au-golf__Q3__015`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : a = g.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `slam-dunk-au-golf__Q3__016`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = 0 ; ay = −g.

### Fiche `slam-dunk-au-golf__Q3__017`
Question Q3 (0,75 pt) : Déterminer les expressions de ax et ay.
Corrigé (pour toi seulement) : Système {balle}, référentiel galiléen, poids seul : m·a = m·g ⇒ a = g ; ax = 0, ay = −g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, bilan des forces (poids seul).
    → à la place, l'élève commet cette erreur : Ajoute une force de frappe.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : a = g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = 0 ; ay = −g.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `slam-dunk-au-golf__Q4__002`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position : x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.

### Fiche `slam-dunk-au-golf__Q4__003`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position : x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `slam-dunk-au-golf__Q4__004`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Constantes déterminées par les conditions initiales sur la vitesse.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position : x(0) = 0, y(0) = h.

### Fiche `slam-dunk-au-golf__Q4__005`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Constantes déterminées par les conditions initiales sur la vitesse.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position : x(0) = 0, y(0) = h.

### Fiche `slam-dunk-au-golf__Q4__006`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Constantes déterminées par les conditions initiales sur la vitesse.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position : x(0) = 0, y(0) = h.

### Fiche `slam-dunk-au-golf__Q4__007`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position : x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `slam-dunk-au-golf__Q4__008`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Constantes déterminées par les conditions initiales sur la vitesse.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position : x(0) = 0, y(0) = h.

### Fiche `slam-dunk-au-golf__Q4__009`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position : x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Prend y(0) = 0.

### Fiche `slam-dunk-au-golf__Q4__010`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Inverse cos et sin.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
    → à la place, l'élève commet cette erreur : Oublie le ½.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position : x(0) = 0, y(0) = h.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `slam-dunk-au-golf__Q4__011`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de v.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conditions initiales sur la position : x(0) = 0, y(0) = h.

### Fiche `slam-dunk-au-golf__Q4__012`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coordonnées de v0 : v0·cos α et v0·sin α.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Constantes déterminées par les conditions initiales sur la vitesse.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position : x(0) = 0, y(0) = h.

### Fiche `slam-dunk-au-golf__Q4__013`
Question Q4 (1,25 pt) : Montrer que x(t) = v0·cos(α)·t et y(t) = −½·g·t² + v0·sin(α)·t + h.
Corrigé (pour toi seulement) : Primitives : vx = v0·cos α, vy = −g·t + v0·sin α (conditions initiales sur v). Puis x = v0·cos α·t, y = −½gt² + v0·sin α·t + h (x(0) = 0, y(0) = h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de a.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coordonnées de v0 : v0·cos α et v0·sin α.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Constantes déterminées par les conditions initiales sur la vitesse.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de v.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conditions initiales sur la position : x(0) = 0, y(0) = h.
