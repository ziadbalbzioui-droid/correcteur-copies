# Lot 014 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_014.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Cargo dirigeable
Contexte et données : Dirigeable : V = 180 000 m³ ; masse avant remplissage md = 65 t. Données : MHe = 4,0 g/mol ; R = 8,314 J·K^−1·mol^−1 ; T(K) = θ(°C) + 273 ; 1,0 bar = 1,0×10^5 Pa ; g = 9,8 m/s². Rempli d'hélium (gaz parfait) à P = 1,1 bar et θ = 25 °C. Propositions pour la poussée d'Archimède : Pa = ρair·V·g ; Pa = mair·V·g ; Pa = −ρair·V·g (vecteurs). Lecture sur la figure 1 : ρair(3 000 m) ≈ 0,87 kg/m³ ; ρair diminue avec l'altitude. Partie 2 : réservoir d'eau, diamètre en A dA = 3,0 m, sortie en B dB = 15 cm, ρeau = 1 000 kg/m³, H = zA − zB = 30 m ; Bernoulli : P + ½ρv² + ρgz = constante ; Dv = v·S ; pressions en A et B égales à la pression atmosphérique. Charge : morceau de bois de 8 t.

### Fiche `cargo-dirigeable__Q2__014`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__015`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__016`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).
    → à la place, l'élève commet cette erreur : Choisit ρair·V·g.

### Fiche `cargo-dirigeable__Q2__017`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `cargo-dirigeable__Q3__002`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρair ≈ 0,87 kg/m³ lu sur la figure.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q3__003`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q3__004`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρair ≈ 0,87 kg/m³ lu sur la figure.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q3__005`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρair ≈ 0,87 kg/m³ lu sur la figure.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q3__006`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q3__007`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pa ≈ 1,5×10^6 N.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `cargo-dirigeable__Q3__008`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q3__009`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q3__010`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pa ≈ 1,5×10^6 N.
    → à la place, l'élève commet cette erreur : Utilise la masse volumique de l'hélium.

### Fiche `cargo-dirigeable__Q3__011`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pa ≈ 1,5×10^6 N.
    → à la place, l'élève commet cette erreur : Utilise la masse volumique de l'hélium.

### Fiche `cargo-dirigeable__Q3__012`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρair ≈ 0,87 kg/m³ lu sur la figure.
    → à la place, l'élève commet cette erreur : Utilise ρair au niveau du sol (1,2 kg/m³).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pa ≈ 1,5×10^6 N.
    → à la place, l'élève commet cette erreur : Utilise la masse volumique de l'hélium.

### Fiche `cargo-dirigeable__Q3__013`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q3__014`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρair ≈ 0,87 kg/m³ lu sur la figure.
    → à la place, l'élève commet cette erreur : Utilise ρair au niveau du sol (1,2 kg/m³).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pa ≈ 1,5×10^6 N.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `cargo-dirigeable__Q3__015`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρair ≈ 0,87 kg/m³ lu sur la figure.
    → à la place, l'élève commet cette erreur : Utilise ρair au niveau du sol (1,2 kg/m³).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pa ≈ 1,5×10^6 N.
    → à la place, l'élève commet cette erreur : Utilise la masse volumique de l'hélium.

### Fiche `cargo-dirigeable__Q3__016`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρair ≈ 0,87 kg/m³ lu sur la figure.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q3__017`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q4__002`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diminue, car ρair diminue.
    → à la place, l'élève commet cette erreur : Dit qu'elle augmente car le dirigeable « monte ».

### Fiche `cargo-dirigeable__Q4__003`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__004`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__005`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__006`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__007`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__008`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__009`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__010`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diminue, car ρair diminue.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `cargo-dirigeable__Q4__011`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__012`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diminue, car ρair diminue.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `cargo-dirigeable__Q4__013`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__014`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__015`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diminue, car ρair diminue.
    → à la place, l'élève commet cette erreur : Dit qu'elle augmente car le dirigeable « monte ».

### Fiche `cargo-dirigeable__Q4__016`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__017`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q5__002`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
    → à la place, l'élève commet cette erreur : Cite la 3e loi de Newton (actions réciproques).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + Pa = 0 (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit Pa > P pour « voler ».

### Fiche `cargo-dirigeable__Q5__003`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1re loi de Newton citée (ou 2e avec a = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + Pa = 0 (vecteurs).

### Fiche `cargo-dirigeable__Q5__004`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
    → à la place, l'élève commet cette erreur : Cite la 3e loi de Newton (actions réciproques).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + Pa = 0 (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit Pa > P pour « voler ».

### Fiche `cargo-dirigeable__Q5__005`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
    → à la place, l'élève commet cette erreur : Cite la 3e loi de Newton (actions réciproques).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + Pa = 0 (vecteurs).

### Fiche `cargo-dirigeable__Q5__006`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + Pa = 0 (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit Pa > P pour « voler ».

### Fiche `cargo-dirigeable__Q5__007`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1re loi de Newton citée (ou 2e avec a = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + Pa = 0 (vecteurs).

### Fiche `cargo-dirigeable__Q5__008`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1re loi de Newton citée (ou 2e avec a = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + Pa = 0 (vecteurs).

### Fiche `cargo-dirigeable__Q5__009`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1re loi de Newton citée (ou 2e avec a = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + Pa = 0 (vecteurs).

### Fiche `cargo-dirigeable__Q5__010`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + Pa = 0 (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit Pa > P pour « voler ».

### Fiche `cargo-dirigeable__Q5__011`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1re loi de Newton citée (ou 2e avec a = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + Pa = 0 (vecteurs).

### Fiche `cargo-dirigeable__Q5__012`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + Pa = 0 (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit Pa > P pour « voler ».

### Fiche `cargo-dirigeable__Q5__013`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
    → à la place, l'élève commet cette erreur : Cite la 3e loi de Newton (actions réciproques).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + Pa = 0 (vecteurs).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `cargo-dirigeable__Q5__014`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
    → à la place, l'élève commet cette erreur : Cite la 3e loi de Newton (actions réciproques).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + Pa = 0 (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit Pa > P pour « voler ».

### Fiche `cargo-dirigeable__Q5__015`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1re loi de Newton citée (ou 2e avec a = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + Pa = 0 (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit Pa > P pour « voler ».
