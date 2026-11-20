# Lot 079 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_079.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La physique s'invite sur un terrain de rugby
Contexte et données : Chandelle au rugby : ballon assimilé à un point G, référentiel terrestre galiléen, axes (Ox, Oz) avec Oz vers le haut, frottements négligés. g = 9,81 m/s² ; v0 = 20,5 m/s (l'énoncé écrit km/h par erreur ; le corrigé utilise m/s) ; h = 90 cm ; α = 70°. Le joueur récupère le ballon à t = 3,82 s. Julien Marchand sprinte à 25,7 km/h en moyenne. Programme Python : ligne 8, m = 0.440 (kg) ; ligne 9, g = 9.81 ; ligne 26, … = (vx**2 + vz**2)**(1/2) ; ligne 27, … = 0.5 * m * v**2 ; lignes 28 (Ep) et 29 (Em) à compléter, avec Ep = 0 si z = 0. Figure 3 : courbe 1 constante ; courbe 2 faible au départ, maximale au sommet ; courbe 3 élevée au départ, minimale au sommet. Le ballon est récupéré à 2,90 m d'altitude.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__016`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0 (quelques cm), calculatrice en degrés.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q3__017`
Question Q3 (0,5 pt) : Vérifier que le vol dure 3,97 s jusqu'à ce que le ballon touche le sol.
Corrigé (pour toi seulement) : z(3,97) = −½×9,81×3,97² + 20,5×sin 70°×3,97 + 0,90 ≈ 0,07 m ≈ 0 : cohérent aux arrondis près.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Résoudre l'équation du second degré z(t) = 0.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vérifier que z(3,97 s) ≈ 0 (ou résoudre z = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0 (quelques cm), calculatrice en degrés.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__002`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2,9 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__003`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2,9 m.
    → à la place, l'élève commet cette erreur : Oublie le terme h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h converti en m (0,90) et unité.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__004`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2,9 m.
    → à la place, l'élève commet cette erreur : Oublie le terme h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : h = 90.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__005`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2,9 m.
    → à la place, l'élève commet cette erreur : Oublie le terme h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__006`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2,9 m.
    → à la place, l'élève commet cette erreur : Oublie le terme h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : h = 90.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__007`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2,9 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__008`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2,9 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h converti en m (0,90) et unité.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__009`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2,9 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : h = 90.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__010`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2,9 m.
    → à la place, l'élève commet cette erreur : Oublie le terme h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h converti en m (0,90) et unité.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__011`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2,9 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h converti en m (0,90) et unité.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__012`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2,9 m.
    → à la place, l'élève commet cette erreur : Oublie le terme h.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h converti en m (0,90) et unité.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__013`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2,9 m.
    → à la place, l'élève commet cette erreur : Oublie le terme h.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__014`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2,9 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : h = 90.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__015`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 2,9 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__016`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2,9 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : h = 90.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q4__017`
Question Q4 (0,5 pt) : Calculer l'altitude du ballon quand le joueur le récupère (t = 3,82 s).
Corrigé (pour toi seulement) : z(3,82) = −½×9,81×3,82² + 20,5×sin 70°×3,82 + 0,90 ≈ 2,9 m.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 2,9 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h converti en m (0,90) et unité.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__002`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparer à la vitesse horizontale du ballon.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__003`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparer à la vitesse horizontale du ballon.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__004`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__005`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparer à la vitesse horizontale du ballon.
    → à la place, l'élève commet cette erreur : Compare à v0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx ≈ 7,0 m/s ≈ 25 km/h.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__006`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__007`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__008`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx ≈ 7,0 m/s ≈ 25 km/h.
    → à la place, l'élève commet cette erreur : Oublie de convertir en km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__009`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx ≈ 7,0 m/s ≈ 25 km/h.
    → à la place, l'élève commet cette erreur : Oublie de convertir en km/h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente (il réussit).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__010`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__011`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx ≈ 7,0 m/s ≈ 25 km/h.
    → à la place, l'élève commet cette erreur : Oublie de convertir en km/h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente (il réussit).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__012`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparer à la vitesse horizontale du ballon.
    → à la place, l'élève commet cette erreur : Compare à v0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx ≈ 7,0 m/s ≈ 25 km/h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente (il réussit).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__013`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente (il réussit).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__014`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparer à la vitesse horizontale du ballon.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx ≈ 7,0 m/s ≈ 25 km/h.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__015`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__016`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparer à la vitesse horizontale du ballon.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion cohérente (il réussit).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q5__017`
Question Q5 (0,75 pt) : Déterminer si Julien Marchand (25,7 km/h) aurait pu réussir cette chandelle.
Corrigé (pour toi seulement) : Il doit avancer à la vitesse horizontale du ballon : vx = 20,5×cos 70° ≈ 7,0 m/s ≈ 25 km/h ≤ 25,7 km/h : il peut réussir.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparer à la vitesse horizontale du ballon.
    → à la place, l'élève commet cette erreur : Compare à v0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vx ≈ 7,0 m/s ≈ 25 km/h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente (il réussit).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__002`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : Répond 9,81.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__003`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__004`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,440 kg.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__005`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__006`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,440 kg.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__007`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : Répond 9,81.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__008`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,440 kg.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__009`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,440 kg.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__010`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__011`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,440 kg.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__012`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__013`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,440 kg.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__014`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : Répond 9,81.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__015`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,440 kg.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__016`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = 0,440 kg.

### Fiche `la-physique-s-invite-sur-un-terrain-de-rugby__Q6__017`
Question Q6 (0,25 pt) : Relever dans le code la masse du ballon.
Corrigé (pour toi seulement) : m = 0,440 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = 0,440 kg.
    → à la place, l'élève commet cette erreur : Répond 9,81.
