# Lot 083 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_083.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La viscosité du glycérol
Contexte et données : Bille métallique de masse m et de rayon R lâchée sans vitesse initiale dans un fluide ; axe Oz vertical vers le bas. Forces : poids P ; poussée d'Archimède A, verticale vers le haut, A = ρF·VF·g ; frottement F, vertical vers le haut, F = k·v. Référentiel terrestre galiléen. Solution admise : v = vlim·(1 − e^(−t/τ)), τ = m/k. Autre expression : k = 6π·η·R. Données : m = 3,30×10^−5 kg ; Vbille = 4,19×10^−9 m³ ; R = 1,00×10^−3 m ; ρglycérol = 1 260 kg/m³ ; g = 9,81 m/s² ; L = 5,0×10^−1 m ; expérience 1 : Δt = 50,9 s. Document 3 (η en kg·m^−1·s^−1) : 1,47 ; 1,50 ; 1,48 ; 1,45 ; 1,52 ; 1,46. u(moyenne) = σn−1/√N ; σn−1 = 2,6×10^−2 ; ηref = 1,49 ; compatibilité : |X − Xref|/u(X).

### Fiche `la-viscosite-du-glycerol__Q6__008`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de k.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__009`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de k.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__010`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de k.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__011`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__012`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__013`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__014`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__015`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de k.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__016`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de k.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__017`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q7__002`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement uniforme entre les graduations, donc v = L/Δt.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'emploi de L/Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,82×10^−3 m/s.

### Fiche `la-viscosite-du-glycerol__Q7__003`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,82×10^−3 m/s.

### Fiche `la-viscosite-du-glycerol__Q7__004`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement uniforme entre les graduations, donc v = L/Δt.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,82×10^−3 m/s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `la-viscosite-du-glycerol__Q7__005`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,82×10^−3 m/s.

### Fiche `la-viscosite-du-glycerol__Q7__006`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement uniforme entre les graduations, donc v = L/Δt.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'emploi de L/Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,82×10^−3 m/s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-viscosite-du-glycerol__Q7__007`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement uniforme entre les graduations, donc v = L/Δt.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'emploi de L/Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,82×10^−3 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `la-viscosite-du-glycerol__Q7__008`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,82×10^−3 m/s.

### Fiche `la-viscosite-du-glycerol__Q7__009`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,82×10^−3 m/s.
    → à la place, l'élève commet cette erreur : Calcule Δt/L.

### Fiche `la-viscosite-du-glycerol__Q7__010`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,82×10^−3 m/s.
    → à la place, l'élève commet cette erreur : Calcule Δt/L.

### Fiche `la-viscosite-du-glycerol__Q7__011`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,82×10^−3 m/s.

### Fiche `la-viscosite-du-glycerol__Q7__012`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,82×10^−3 m/s.

### Fiche `la-viscosite-du-glycerol__Q7__013`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement uniforme entre les graduations, donc v = L/Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,82×10^−3 m/s.

### Fiche `la-viscosite-du-glycerol__Q7__014`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement uniforme entre les graduations, donc v = L/Δt.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'emploi de L/Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,82×10^−3 m/s.
    → à la place, l'élève commet cette erreur : Calcule Δt/L.

### Fiche `la-viscosite-du-glycerol__Q7__015`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement uniforme entre les graduations, donc v = L/Δt.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'emploi de L/Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,82×10^−3 m/s.
    → à la place, l'élève commet cette erreur : Calcule Δt/L.

### Fiche `la-viscosite-du-glycerol__Q7__016`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement uniforme entre les graduations, donc v = L/Δt.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'emploi de L/Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9,82×10^−3 m/s.

### Fiche `la-viscosite-du-glycerol__Q7__017`
Question Q7 (0,5 pt) : Montrer que vlim = 9,82×10^−3 m/s pour l'expérience n°1 (L = 0,50 m, Δt = 50,9 s).
Corrigé (pour toi seulement) : Régime permanent atteint, vitesse constante : vlim = L/Δt = 0,50/50,9 ≈ 9,82×10^−3 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement uniforme entre les graduations, donc v = L/Δt.
    → à la place, l'élève commet cette erreur : Ne justifie pas l'emploi de L/Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9,82×10^−3 m/s.
    → à la place, l'élève commet cette erreur : Calcule Δt/L.

### Fiche `la-viscosite-du-glycerol__Q8__002`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VF = Vbille.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 1,47.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kg·m^−1·s^−1.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `la-viscosite-du-glycerol__Q8__003`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VF = Vbille.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__004`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VF = Vbille.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__005`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VF = Vbille.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__006`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VF = Vbille.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__007`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VF = Vbille.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__008`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VF = Vbille.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 1,47.
    → à la place, l'élève commet cette erreur : Oublie le facteur π.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__009`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VF = Vbille.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__010`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VF = Vbille.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__011`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VF = Vbille.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kg·m^−1·s^−1.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `la-viscosite-du-glycerol__Q8__012`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VF = Vbille.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 1,47.
    → à la place, l'élève commet cette erreur : Oublie le terme de poussée d'Archimède (η ≈ 1,78).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kg·m^−1·s^−1.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `la-viscosite-du-glycerol__Q8__013`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VF = Vbille.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kg·m^−1·s^−1.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `la-viscosite-du-glycerol__Q8__014`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VF = Vbille.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kg·m^−1·s^−1.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `la-viscosite-du-glycerol__Q8__015`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VF = Vbille.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__016`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VF = Vbille.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 1,47.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kg·m^−1·s^−1.

### Fiche `la-viscosite-du-glycerol__Q8__017`
Question Q8 (0,75 pt) : Calculer la viscosité du glycérol avec les données de l'expérience n°1.
Corrigé (pour toi seulement) : η = 9,81×(3,30×10^−5 − 1 260×4,19×10^−9)/(6π×1,00×10^−3×9,82×10^−3) ≈ 1,47 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VF = Vbille.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 1,47.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kg·m^−1·s^−1.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `la-viscosite-du-glycerol__Q9__002`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 1,48.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√N ≈ 0,011.
    → à la place, l'élève commet cette erreur : Divise par N au lieu de √N.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `la-viscosite-du-glycerol__Q9__003`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.

### Fiche `la-viscosite-du-glycerol__Q9__004`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 1,48.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `la-viscosite-du-glycerol__Q9__005`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√N ≈ 0,011.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.
    → à la place, l'élève commet cette erreur : Garde 5 décimales sur l'incertitude.

### Fiche `la-viscosite-du-glycerol__Q9__006`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 1,48.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√N ≈ 0,011.
    → à la place, l'élève commet cette erreur : Divise par N au lieu de √N.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.
    → à la place, l'élève commet cette erreur : Garde 5 décimales sur l'incertitude.

### Fiche `la-viscosite-du-glycerol__Q9__007`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.

### Fiche `la-viscosite-du-glycerol__Q9__008`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moyenne ≈ 1,48.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `la-viscosite-du-glycerol__Q9__009`
Question Q9 (0,75 pt) : Calculer la valeur moyenne η̄ et l'incertitude-type u(η̄) (σn−1 = 2,6×10^−2, N = 6).
Corrigé (pour toi seulement) : η̄ = 8,88/6 ≈ 1,48 ; u = 2,6×10^−2/√6 ≈ 1,1×10^−2 → 0,02 (arrondi par excès) ; η = 1,48 ± 0,02 kg·m^−1·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 1,48.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u = σ/√N ≈ 0,011.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture du résultat avec incertitude (1 chiffre significatif) et unité.
    → à la place, l'élève commet cette erreur : Garde 5 décimales sur l'incertitude.
