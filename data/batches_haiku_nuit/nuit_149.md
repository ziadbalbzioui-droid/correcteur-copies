# Lot 149 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_149.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Radar pédagogique équipé d'un panneau solaire
Contexte et données : Panneau photovoltaïque 850 mm × 950 mm, rendement annoncé 20 % ; Plum = E×S ; éclairement moyen E = 600 W/m². Figure 3 : sur la courbe P(U) à 600 W/m², le maximum vaut 100 W. Modèle de radar en classe : émetteur et récepteur d'ultrasons fixes, plaque sur un chariot à vitesse constante. Température 21,0 °C, donc v(son) = 344,25 m/s (tableau). Δf = 2·fE·vchariot/v. Chronophotographie (figure 7) : 13 intervalles entre t0 = 0 et t13 = 0,429 s ; positions x6 = 19,8 mm, x8 = 26,2 mm, x10 = 32,8 mm, x12 = 39,3 mm. Figure 8a (courbe A) : points à peu près constants autour de 0,096 m/s ; figure 8b (courbe B) : droite passant par l'origine et par le point (0,25 s ; 0,024 m). Figure 9 (chariot immobile) : 5 périodes du signal reçu entre 20 µs et 138 µs. Chariot en mouvement vers le radar : Δf = 22,7 Hz.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__012`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de lecture correct (0,25 s ; 0,024 m).
    → à la place, l'élève commet cette erreur : Lecture d'un point hors de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,6×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Calcule t/x.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__013`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__014`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,6×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__015`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de lecture correct (0,25 s ; 0,024 m).
    → à la place, l'élève commet cette erreur : Lecture d'un point hors de la droite.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,6×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Calcule t/x.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__016`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode : coefficient directeur de x(t) ou moyenne de vx.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q6__017`
Question Q6 (0,75 pt) : Estimer la vitesse moyenne du chariot à partir d'une des figures 8a ou 8b.
Corrigé (pour toi seulement) : Figure 8b : droite passant par l'origine, coefficient directeur 0,024/0,25 ≈ 9,6×10^−2 m/s (ou figure 8a : valeur moyenne ≈ 9,6×10^−2 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : coefficient directeur de x(t) ou moyenne de vx.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de lecture correct (0,25 s ; 0,024 m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,6×10^−2 m/s.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__002`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'égalité fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__003`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'égalité fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__004`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : f = 1/T ≈ 42 kHz.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__005`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chariot immobile : fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__006`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : f = 1/T ≈ 42 kHz.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'égalité fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__007`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : f = 1/T ≈ 42 kHz.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'égalité fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__008`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chariot immobile : fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__009`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chariot immobile : fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__010`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chariot immobile : fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__011`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : f = 1/T ≈ 42 kHz.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'égalité fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__012`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'égalité fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__013`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
    → à la place, l'élève commet cette erreur : Mesure une seule période imprécisément (ou 138 µs/5).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : f = 1/T ≈ 42 kHz.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chariot immobile : fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__014`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : f = 1/T ≈ 42 kHz.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chariot immobile : fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__015`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'égalité fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__016`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Chariot immobile : fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q7__017`
Question Q7 (0,75 pt) : Déterminer la période TR du signal reçu (chariot immobile) et en déduire que fE = 42 kHz.
Corrigé (pour toi seulement) : 5 périodes entre 20 et 138 µs : TR = 118/5 = 23,6 µs ; fR = 1/TR ≈ 4,24×10^4 Hz. Chariot immobile, pas d'effet Doppler : fE = fR ≈ 42 kHz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : TR ≈ 23,6 µs (mesure sur plusieurs périodes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : f = 1/T ≈ 42 kHz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Chariot immobile : fE = fR.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__002`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__003`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : valeurs proches.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__004`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__005`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__006`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vchariot = Δf·v/(2fE).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,3×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : valeurs proches.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__007`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vchariot = Δf·v/(2fE).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 344,25 m/s à 21 °C.
    → à la place, l'élève commet cette erreur : Utilise c = 3,00×10^8 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : valeurs proches.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__008`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 344,25 m/s à 21 °C.
    → à la place, l'élève commet cette erreur : Utilise c = 3,00×10^8 m/s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,3×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__009`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 344,25 m/s à 21 °C.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,3×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__010`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__011`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : valeurs proches.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__012`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vchariot = Δf·v/(2fE).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 344,25 m/s à 21 °C.
    → à la place, l'élève commet cette erreur : Utilise c = 3,00×10^8 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : valeurs proches.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__013`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__014`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__015`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vchariot = Δf·v/(2fE).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 344,25 m/s à 21 °C.
    → à la place, l'élève commet cette erreur : Utilise c = 3,00×10^8 m/s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,3×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : valeurs proches.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__016`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vchariot = Δf·v/(2fE).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 344,25 m/s à 21 °C.
    → à la place, l'élève commet cette erreur : Utilise c = 3,00×10^8 m/s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,3×10^−2 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

### Fiche `radar-pedagogique-equipe-d-un-panneau-solaire__Q8__017`
Question Q8 (1 pt) : Calculer vchariot par effet Doppler (Δf = 22,7 Hz) et comparer aux résultats de Q4 et Q6.
Corrigé (pour toi seulement) : vchariot = Δf·v/(2fE) = 22,7×344,25/(2×42×10^3) ≈ 9,3×10^−2 m/s, proche de 9,6 à 9,9×10^−2 m/s obtenus avant (écarts de quelques mm/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vchariot = Δf·v/(2fE).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 344,25 m/s à 21 °C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,3×10^−2 m/s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison : valeurs proches.

---
## Exercice : Satellites de communication
Contexte et données : Satellite de masse m sur orbite circulaire géostationnaire d'altitude h, soumis uniquement à la force gravitationnelle de la Terre (centre O, masse MT, rayon RT). Repère de Frenet (S, uN, uT). Document : les satellites géostationnaires survolent toujours la même zone (antenne fixe, large couverture, peu de satellites suffisent) ; les satellites LEO (400 à 1 000 km) ont un délai de transmission plus court mais il en faut des milliers (encombrement, pannes, débris, impact environnemental). Figure 1 : T² en fonction de r³ est une droite passant par l'origine, coefficient directeur k = 9,85×10^−14 s²·m^−3. Données : G = 6,67×10^−11 SI ; RT = 6,38×10^3 km ; période de rotation de la Terre TT = 23 h 56 min 4 s ; c = 3,00×10^8 m/s.

### Fiche `satellites-de-communication__Q1__002`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Référentiel géocentrique.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `satellites-de-communication__Q1__003`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__004`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__005`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__006`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__007`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__008`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__009`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Référentiel géocentrique.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `satellites-de-communication__Q1__010`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__011`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.

### Fiche `satellites-de-communication__Q1__012`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Référentiel géocentrique.
    → à la place, l'élève commet cette erreur : Répond « référentiel terrestre ».

### Fiche `satellites-de-communication__Q1__013`
Question Q1 (0,25 pt) : Nommer le référentiel par rapport auquel le mouvement du satellite est étudié.
Corrigé (pour toi seulement) : Le référentiel géocentrique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Référentiel géocentrique.
