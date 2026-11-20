# Lot 073 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_073.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-physique-au-service-du-vigneron__Q10__004`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une réaction du support.

### Fiche `la-physique-au-service-du-vigneron__Q10__005`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `la-physique-au-service-du-vigneron__Q10__006`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `la-physique-au-service-du-vigneron__Q10__007`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poussée d'Archimède.

### Fiche `la-physique-au-service-du-vigneron__Q10__008`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poussée d'Archimède.

### Fiche `la-physique-au-service-du-vigneron__Q10__009`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une réaction du support.

### Fiche `la-physique-au-service-du-vigneron__Q10__010`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `la-physique-au-service-du-vigneron__Q10__011`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une réaction du support.

### Fiche `la-physique-au-service-du-vigneron__Q10__012`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `la-physique-au-service-du-vigneron__Q10__013`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poussée d'Archimède.

### Fiche `la-physique-au-service-du-vigneron__Q10__014`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poussée d'Archimède.

### Fiche `la-physique-au-service-du-vigneron__Q10__015`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poussée d'Archimède.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une réaction du support.

### Fiche `la-physique-au-service-du-vigneron__Q10__016`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poussée d'Archimède.

### Fiche `la-physique-au-service-du-vigneron__Q10__017`
Question Q10 (0,5 pt) : Identifier les deux forces agissant sur le mustimètre en équilibre dans le jus.
Corrigé (pour toi seulement) : Son poids et la poussée d'Archimède exercée par le jus.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poussée d'Archimède.

### Fiche `la-physique-au-service-du-vigneron__Q11__002`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : P = πA.
    → à la place, l'élève commet cette erreur : Écrit P > πA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m0 = ρjus·V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume immergé V = V0 + ST·hT.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Développement correct.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q11__003`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : P = πA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
    → à la place, l'élève commet cette erreur : Oublie le volume V0 du tube large.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q11__004`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : P = πA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m0 = ρjus·V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume immergé V = V0 + ST·hT.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q11__005`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : P = πA.
    → à la place, l'élève commet cette erreur : Écrit P > πA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
    → à la place, l'élève commet cette erreur : Oublie le volume V0 du tube large.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Développement correct.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale de hT.
    → à la place, l'élève commet cette erreur : Erreur de signe sur le terme V0/ST.

### Fiche `la-physique-au-service-du-vigneron__Q11__006`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : P = πA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q11__007`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : P = πA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q11__008`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : P = πA.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale de hT.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `la-physique-au-service-du-vigneron__Q11__009`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : P = πA.
    → à la place, l'élève commet cette erreur : Écrit P > πA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m0 = ρjus·V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
    → à la place, l'élève commet cette erreur : Oublie le volume V0 du tube large.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Développement correct.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q11__010`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : P = πA.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume immergé V = V0 + ST·hT.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Développement correct.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q11__011`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : P = πA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m0 = ρjus·V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume immergé V = V0 + ST·hT.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Développement correct.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q11__012`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : P = πA.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume immergé V = V0 + ST·hT.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale de hT.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `la-physique-au-service-du-vigneron__Q11__013`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : P = πA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m0 = ρjus·V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q11__014`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : P = πA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume immergé V = V0 + ST·hT.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale de hT.
    → à la place, l'élève commet cette erreur : Erreur de signe sur le terme V0/ST.

### Fiche `la-physique-au-service-du-vigneron__Q11__015`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : P = πA.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m0 = ρjus·V.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale de hT.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `la-physique-au-service-du-vigneron__Q11__016`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : P = πA.
    → à la place, l'élève commet cette erreur : Écrit P > πA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m0 = ρjus·V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume immergé V = V0 + ST·hT.
    → à la place, l'élève commet cette erreur : Oublie le volume V0 du tube large.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Développement correct.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale de hT.
    → à la place, l'élève commet cette erreur : Erreur de signe sur le terme V0/ST.

### Fiche `la-physique-au-service-du-vigneron__Q11__017`
Question Q11 (1,25 pt) : Montrer que hT = m0/(ρjus·ST) − V0/ST.
Corrigé (pour toi seulement) : Équilibre (principe d'inertie) : P = πA ⇒ m0·g = ρjus·V·g, avec le volume immergé V = V0 + ST·hT. Donc m0 = ρjus(V0 + ST·hT) ⇒ hT = m0/(ρjus·ST) − V0/ST.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : P = πA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m0 = ρjus·V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume immergé V = V0 + ST·hT.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Développement correct.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale de hT.

### Fiche `la-physique-au-service-du-vigneron__Q12__002`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.
    → à la place, l'élève commet cette erreur : Conclut que hT diminue.

### Fiche `la-physique-au-service-du-vigneron__Q12__003`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
    → à la place, l'élève commet cette erreur : Argument « le liquide est plus léger donc l'objet est plus lourd » sans lien avec la formule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.
    → à la place, l'élève commet cette erreur : Conclut que hT diminue.

### Fiche `la-physique-au-service-du-vigneron__Q12__004`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'expression de hT (ρjus au dénominateur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT augmente : le mustimètre s'enfonce.

### Fiche `la-physique-au-service-du-vigneron__Q12__005`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
    → à la place, l'élève commet cette erreur : Argument « le liquide est plus léger donc l'objet est plus lourd » sans lien avec la formule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.
    → à la place, l'élève commet cette erreur : Conclut que hT diminue.

### Fiche `la-physique-au-service-du-vigneron__Q12__006`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.
    → à la place, l'élève commet cette erreur : Conclut que hT diminue.

### Fiche `la-physique-au-service-du-vigneron__Q12__007`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'expression de hT (ρjus au dénominateur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT augmente : le mustimètre s'enfonce.

### Fiche `la-physique-au-service-du-vigneron__Q12__008`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'expression de hT (ρjus au dénominateur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT augmente : le mustimètre s'enfonce.

### Fiche `la-physique-au-service-du-vigneron__Q12__009`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
    → à la place, l'élève commet cette erreur : Argument « le liquide est plus léger donc l'objet est plus lourd » sans lien avec la formule.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT augmente : le mustimètre s'enfonce.

### Fiche `la-physique-au-service-du-vigneron__Q12__010`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'expression de hT (ρjus au dénominateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-physique-au-service-du-vigneron__Q12__011`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
    → à la place, l'élève commet cette erreur : Argument « le liquide est plus léger donc l'objet est plus lourd » sans lien avec la formule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.
    → à la place, l'élève commet cette erreur : Conclut que hT diminue.

### Fiche `la-physique-au-service-du-vigneron__Q12__012`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'expression de hT (ρjus au dénominateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.
    → à la place, l'élève commet cette erreur : Conclut que hT diminue.

### Fiche `la-physique-au-service-du-vigneron__Q12__013`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.

### Fiche `la-physique-au-service-du-vigneron__Q12__014`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
    → à la place, l'élève commet cette erreur : Argument « le liquide est plus léger donc l'objet est plus lourd » sans lien avec la formule.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT augmente : le mustimètre s'enfonce.

### Fiche `la-physique-au-service-du-vigneron__Q12__015`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'expression de hT (ρjus au dénominateur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT augmente : le mustimètre s'enfonce.

### Fiche `la-physique-au-service-du-vigneron__Q12__016`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation de l'expression de hT (ρjus au dénominateur).
    → à la place, l'élève commet cette erreur : Argument « le liquide est plus léger donc l'objet est plus lourd » sans lien avec la formule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `la-physique-au-service-du-vigneron__Q12__017`
Question Q12 (0,5 pt) : Justifier qualitativement que le mustimètre s'enfonce quand la masse volumique du jus diminue.
Corrigé (pour toi seulement) : Si ρjus diminue, m0/(ρjus·ST) augmente et V0/ST reste constant : hT augmente, le mustimètre s'enfonce.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation de l'expression de hT (ρjus au dénominateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT augmente : le mustimètre s'enfonce.
    → à la place, l'élève commet cette erreur : Conclut que hT diminue.

### Fiche `la-physique-au-service-du-vigneron__Q13__002`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__003`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (g → kg, mL → m³, cm → m).
    → à la place, l'élève commet cette erreur : Mélange mL et m³.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__004`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
    → à la place, l'élève commet cette erreur : Utilise hT = 1 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (g → kg, mL → m³, cm → m).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ≈ 9,8×10^2 kg/m³.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-physique-au-service-du-vigneron__Q13__005`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ≈ 9,8×10^2 kg/m³.
