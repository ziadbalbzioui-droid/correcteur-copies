# Lot 016 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_016.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `cargo-dirigeable__Q9__002`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__003`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 19 s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire critique (modèle idéal, durée sous-estimée).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `cargo-dirigeable__Q9__004`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
    → à la place, l'élève commet cette erreur : Confond la masse et le volume (8 000 m³).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire critique (modèle idéal, durée sous-estimée).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `cargo-dirigeable__Q9__005`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__006`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
    → à la place, l'élève commet cette erreur : Utilise le diamètre au lieu du rayon dans π·r².
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 19 s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire critique (modèle idéal, durée sous-estimée).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `cargo-dirigeable__Q9__007`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__008`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 19 s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__009`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 19 s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__010`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 19 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__011`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 19 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__012`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__013`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
    → à la place, l'élève commet cette erreur : Confond la masse et le volume (8 000 m³).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
    → à la place, l'élève commet cette erreur : Utilise le diamètre au lieu du rayon dans π·r².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__014`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
    → à la place, l'élève commet cette erreur : Confond la masse et le volume (8 000 m³).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 19 s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire critique (modèle idéal, durée sous-estimée).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `cargo-dirigeable__Q9__015`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__016`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
    → à la place, l'élève commet cette erreur : Confond la masse et le volume (8 000 m³).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
    → à la place, l'élève commet cette erreur : Utilise le diamètre au lieu du rayon dans π·r².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire critique (modèle idéal, durée sous-estimée).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `cargo-dirigeable__Q9__017`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Volume d'eau à vider = 8 m³.
    → à la place, l'élève commet cette erreur : Confond la masse et le volume (8 000 m³).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
    → à la place, l'élève commet cette erreur : Utilise le diamètre au lieu du rayon dans π·r².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

---
## Exercice : Coloration de la laine
Contexte et données : Synthèse d'un colorant à partir d'acide sulfanilique (M = 173,2 g/mol) et de β-naphtol (M = 144,2 g/mol), avec l'acide nitreux HNO2 en excès ; colorant M = 328,3 g/mol ; stœchiométrie 1 : 1 : 1 entre acide sulfanilique, β-naphtol et colorant. Étape 1 du mécanisme : l'ion nitrite NO2− (oxygène porteur d'une charge négative et de doublets non liants) réagit avec H+. Masses introduites : 0,87 g d'acide sulfanilique et 0,72 g de β-naphtol ; masse obtenue 1,53 g. Spectre d'absorption du colorant : maximum vers 480 nm (bleu) ; sur le cercle chromatique, la couleur complémentaire du bleu est l'orange. Vinaigre à 8° : C0 attendue = 1,360 mol/L ; VA = 10,0 mL de vinaigre dilué 10 fois titrés par la soude CB = 0,10 mol/L (bleu de thymol) ; CH3COOH + HO− → CH3COO− + H2O. Douze titrages : VE1 = 13,50 mL ; les concentrations C vont de 1,350 à 1,375 mol/L. Propositions : moyenne 1,9155 / 1,3750 / 1,3621 ; écart-type 0,009 / 0,237 / 1,370. u(Cmoy) = σ/√n ; compatibilité : |x − xref|/u(x).

### Fiche `coloration-de-la-laine__Q10__002`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).
    → à la place, l'élève commet cette erreur : Écrit 1,3621 ± 0,003.

### Fiche `coloration-de-la-laine__Q10__003`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1,362 mol/L (décimales cohérentes avec u).

### Fiche `coloration-de-la-laine__Q10__004`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√12 ≈ 0,003.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1,362 mol/L (décimales cohérentes avec u).

### Fiche `coloration-de-la-laine__Q10__005`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).

### Fiche `coloration-de-la-laine__Q10__006`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1,362 mol/L (décimales cohérentes avec u).

### Fiche `coloration-de-la-laine__Q10__007`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = 1,362 mol/L (décimales cohérentes avec u).

### Fiche `coloration-de-la-laine__Q10__008`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).

### Fiche `coloration-de-la-laine__Q10__009`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√12 ≈ 0,003.
    → à la place, l'élève commet cette erreur : Divise par 12.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `coloration-de-la-laine__Q10__010`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).
    → à la place, l'élève commet cette erreur : Écrit 1,3621 ± 0,003.

### Fiche `coloration-de-la-laine__Q10__011`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `coloration-de-la-laine__Q10__012`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√12 ≈ 0,003.
    → à la place, l'élève commet cette erreur : Divise par 12.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).
    → à la place, l'élève commet cette erreur : Écrit 1,3621 ± 0,003.

### Fiche `coloration-de-la-laine__Q10__013`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).

### Fiche `coloration-de-la-laine__Q10__014`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).
    → à la place, l'élève commet cette erreur : Écrit 1,3621 ± 0,003.

### Fiche `coloration-de-la-laine__Q10__015`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).

### Fiche `coloration-de-la-laine__Q10__016`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√12 ≈ 0,003.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).
    → à la place, l'élève commet cette erreur : Écrit 1,3621 ± 0,003.

### Fiche `coloration-de-la-laine__Q10__017`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√12 ≈ 0,003.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `coloration-de-la-laine__Q11__002`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `coloration-de-la-laine__Q11__003`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `coloration-de-la-laine__Q11__004`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `coloration-de-la-laine__Q11__005`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,7.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car les valeurs diffèrent.

### Fiche `coloration-de-la-laine__Q11__006`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,7.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `coloration-de-la-laine__Q11__007`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,7.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car les valeurs diffèrent.

### Fiche `coloration-de-la-laine__Q11__008`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,7.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car les valeurs diffèrent.

### Fiche `coloration-de-la-laine__Q11__009`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `coloration-de-la-laine__Q11__010`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `coloration-de-la-laine__Q11__011`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `coloration-de-la-laine__Q11__012`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car les valeurs diffèrent.

### Fiche `coloration-de-la-laine__Q11__013`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car les valeurs diffèrent.

### Fiche `coloration-de-la-laine__Q11__014`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,7.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car les valeurs diffèrent.

### Fiche `coloration-de-la-laine__Q11__015`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `coloration-de-la-laine__Q11__016`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `coloration-de-la-laine__Q11__017`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `coloration-de-la-laine__Q1__002`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formé puis consommé au cours du mécanisme.
    → à la place, l'élève commet cette erreur : Confond avec un catalyseur (consommé puis régénéré).

### Fiche `coloration-de-la-laine__Q1__003`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formé puis consommé au cours du mécanisme.
    → à la place, l'élève commet cette erreur : Confond avec un catalyseur (consommé puis régénéré).
