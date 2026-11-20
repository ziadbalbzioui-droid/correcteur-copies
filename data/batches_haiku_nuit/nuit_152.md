# Lot 152 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_152.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Sécurité acoustique en atelier
Contexte et données : Protection individuelle obligatoire à partir de 85 dB ; niveau perçu après atténuation acceptable entre 65 et 80 dB. Échelle du document : autour de 85 dB → zone d'inconfort / risque (seuil de danger). L = 10·log(I/I0), I0 = 1,0×10^−12 W/m². Ouvrier sur machine d'intensité I1 = 3,0×10^−4 W/m² ; collègue à proximité : L2 = 80 dB. Figure 1 (atténuation selon le niveau reçu) : à 86 dB, casque et bouchons atténuent de la même façon ; à 110 dB, casque ≈ 36 dB d'atténuation, bouchons ≈ 26 dB. Machine d'usinage : L = 110 dB à d = 20 m ; L' = L − 10·log(d'/d).

### Fiche `securite-acoustique-2__Q1__002`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__003`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__004`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__005`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Oublie le facteur 10 (8,5 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L1 ≈ 85 dB avec unité.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `securite-acoustique-2__Q1__006`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__007`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__008`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Oublie le facteur 10 (8,5 dB).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__009`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L1 ≈ 85 dB avec unité.
    → à la place, l'élève commet cette erreur : Utilise ln au lieu de log (≈ 196 dB).

### Fiche `securite-acoustique-2__Q1__010`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Oublie le facteur 10 (8,5 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L1 ≈ 85 dB avec unité.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `securite-acoustique-2__Q1__011`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Oublie le facteur 10 (8,5 dB).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__012`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L1 ≈ 85 dB avec unité.
    → à la place, l'élève commet cette erreur : Utilise ln au lieu de log (≈ 196 dB).

### Fiche `securite-acoustique-2__Q1__013`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__014`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L1 ≈ 85 dB avec unité.
    → à la place, l'élève commet cette erreur : Utilise ln au lieu de log (≈ 196 dB).

### Fiche `securite-acoustique-2__Q1__015`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q1__016`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L1 ≈ 85 dB avec unité.
    → à la place, l'élève commet cette erreur : Utilise ln au lieu de log (≈ 196 dB).

### Fiche `securite-acoustique-2__Q1__017`
Question Q1 (0,5 pt) : Calculer le niveau d'intensité sonore L1 perçu par l'ouvrier (I1 = 3,0×10^−4 W/m²).
Corrigé (pour toi seulement) : L1 = 10·log(3,0×10^−4/1,0×10^−12) ≈ 85 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L1 ≈ 85 dB avec unité.

### Fiche `securite-acoustique-2__Q2__002`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__003`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconfort / seuil de risque, cohérent avec L1.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `securite-acoustique-2__Q2__004`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__005`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__006`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__007`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconfort / seuil de risque, cohérent avec L1.
    → à la place, l'élève commet cette erreur : Annonce le seuil de douleur.

### Fiche `securite-acoustique-2__Q2__008`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconfort / seuil de risque, cohérent avec L1.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `securite-acoustique-2__Q2__009`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__010`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__011`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__012`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__013`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconfort / seuil de risque, cohérent avec L1.
    → à la place, l'élève commet cette erreur : Annonce le seuil de douleur.

### Fiche `securite-acoustique-2__Q2__014`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconfort / seuil de risque, cohérent avec L1.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `securite-acoustique-2__Q2__015`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconfort / seuil de risque, cohérent avec L1.
    → à la place, l'élève commet cette erreur : Annonce le seuil de douleur.

### Fiche `securite-acoustique-2__Q2__016`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q2__017`
Question Q2 (0,25 pt) : En déduire la conséquence auditive pour l'ouvrier d'après l'échelle du document.
Corrigé (pour toi seulement) : À 85 dB, l'ouvrier ressent de l'inconfort (seuil de risque).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconfort / seuil de risque, cohérent avec L1.

### Fiche `securite-acoustique-2__Q3__002`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = I0·10^(L2/10).
    → à la place, l'élève commet cette erreur : I2 = I0·10^L2 (oubli du /10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Addition des intensités (et non des niveaux).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__003`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__004`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__005`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__006`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__007`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = 1,0×10^−4 W/m².
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Addition des intensités (et non des niveaux).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__008`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = I0·10^(L2/10).
    → à la place, l'élève commet cette erreur : I2 = I0·10^L2 (oubli du /10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Addition des intensités (et non des niveaux).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 86 dB.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `securite-acoustique-2__Q3__009`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__010`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Addition des intensités (et non des niveaux).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__011`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__012`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = I0·10^(L2/10).
    → à la place, l'élève commet cette erreur : I2 = I0·10^L2 (oubli du /10).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = 1,0×10^−4 W/m².
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 86 dB.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `securite-acoustique-2__Q3__013`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = 1,0×10^−4 W/m².
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Addition des intensités (et non des niveaux).
    → à la place, l'élève commet cette erreur : Fait la moyenne des niveaux.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 86 dB.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `securite-acoustique-2__Q3__014`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__015`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q3__016`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 = I0·10^(L2/10).
    → à la place, l'élève commet cette erreur : I2 = I0·10^L2 (oubli du /10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Addition des intensités (et non des niveaux).
    → à la place, l'élève commet cette erreur : Additionne les niveaux : 85 + 80 = 165 dB.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ltotal ≈ 86 dB.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `securite-acoustique-2__Q3__017`
Question Q3 (1 pt) : Montrer que l'ouvrier perçoit un niveau Ltotal = 86 dB (sa machine + l'outil du collègue à 80 dB).
Corrigé (pour toi seulement) : I2 = I0·10^(L2/10) = 1,0×10^−4 W/m². Les intensités s'additionnent : Itotal = 3,0×10^−4 + 1,0×10^−4 = 4,0×10^−4 W/m². Ltotal = 10·log(4,0×10^−4/10^−12) ≈ 86 dB.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = I0·10^(L2/10).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 = 1,0×10^−4 W/m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Addition des intensités (et non des niveaux).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ltotal ≈ 86 dB.

### Fiche `securite-acoustique-2__Q4__002`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : pas de mode plus adapté.

### Fiche `securite-acoustique-2__Q4__003`
Question Q4 (0,5 pt) : Indiquer si un mode de protection est plus adapté qu'un autre pour l'ouvrier (figure 1).
Corrigé (pour toi seulement) : À 86 dB, la figure 1 ne montre pas de différence d'atténuation entre casque et bouchons : aucun n'est plus adapté.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture de la figure à 86 dB : atténuations identiques.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : pas de mode plus adapté.
    → à la place, l'élève commet cette erreur : Recommande le casque « parce qu'il couvre toute l'oreille ».
