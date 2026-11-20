# Lot 082 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_082.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-viscosite-du-glycerol__Q3__006`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__007`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Annonce un mouvement uniformément accéléré.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__008`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__009`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__010`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__011`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__012`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__013`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__014`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Dit que a = g.

### Fiche `la-viscosite-du-glycerol__Q3__015`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__016`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.

### Fiche `la-viscosite-du-glycerol__Q3__017`
Question Q3 (0,5 pt) : Indiquer la nature du mouvement quand v = vlim et préciser l'accélération.
Corrigé (pour toi seulement) : Vitesse constante et trajectoire droite : mouvement rectiligne uniforme ; a = dv/dt = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mouvement rectiligne uniforme.
    → à la place, l'élève commet cette erreur : Annonce un mouvement uniformément accéléré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `la-viscosite-du-glycerol__Q4__002`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__003`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `la-viscosite-du-glycerol__Q4__004`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-viscosite-du-glycerol__Q4__005`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__006`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dv/dt = 0 en régime permanent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__007`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dv/dt = 0 en régime permanent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__008`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__009`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.
    → à la place, l'élève commet cette erreur : k = vlim/(g(m − ρF·VF)).

### Fiche `la-viscosite-du-glycerol__Q4__010`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__011`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__012`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.
    → à la place, l'élève commet cette erreur : k = g(m + ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__013`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__014`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dv/dt = 0 en régime permanent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__015`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.
    → à la place, l'élève commet cette erreur : k = vlim/(g(m − ρF·VF)).

### Fiche `la-viscosite-du-glycerol__Q4__016`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dv/dt = 0 en régime permanent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = g(m − ρF·VF)/vlim.

### Fiche `la-viscosite-du-glycerol__Q4__017`
Question Q4 (0,5 pt) : À l'aide de l'équation (1), exprimer k quand v = vlim.
Corrigé (pour toi seulement) : dv/dt = 0 ⇒ 0 = −k·vlim + m·g − ρF·VF·g ⇒ k = g·(m − ρF·VF)/vlim.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dv/dt = 0 en régime permanent.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : k = g(m − ρF·VF)/vlim.
    → à la place, l'élève commet cette erreur : k = vlim/(g(m − ρF·VF)).

### Fiche `la-viscosite-du-glycerol__Q5__002`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__003`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__004`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__005`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : kg·s^−1 (ou N·s·m^−1).
    → à la place, l'élève commet cette erreur : Trouve kg·m·s^−1.

### Fiche `la-viscosite-du-glycerol__Q5__006`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : kg·s^−1 (ou N·s·m^−1).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `la-viscosite-du-glycerol__Q5__007`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
    → à la place, l'élève commet cette erreur : Donne l'unité sans démarche.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : kg·s^−1 (ou N·s·m^−1).
    → à la place, l'élève commet cette erreur : Trouve kg·m·s^−1.

### Fiche `la-viscosite-du-glycerol__Q5__008`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : À partir de F = k·v : N/(m·s^−1) = kg·s^−1.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__009`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
    → à la place, l'élève commet cette erreur : Donne l'unité sans démarche.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : kg·s^−1 (ou N·s·m^−1).
    → à la place, l'élève commet cette erreur : Trouve kg·m·s^−1.

### Fiche `la-viscosite-du-glycerol__Q5__010`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__011`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__012`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__013`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : kg·s^−1 (ou N·s·m^−1).
    → à la place, l'élève commet cette erreur : Trouve kg·m·s^−1.

### Fiche `la-viscosite-du-glycerol__Q5__014`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__015`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__016`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q5__017`
Question Q5 (0,5 pt) : Déterminer l'unité de k par une analyse des unités.
Corrigé (pour toi seulement) : k = g(m − ρV)/vlim : (m·s^−2 × kg)/(m·s^−1) = kg·s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités à partir d'une relation (F = k·v ou l'expression de Q4).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : kg·s^−1 (ou N·s·m^−1).

### Fiche `la-viscosite-du-glycerol__Q6__002`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de η.
    → à la place, l'élève commet cette erreur : Place 6πR au numérateur.

### Fiche `la-viscosite-du-glycerol__Q6__003`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de η.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-viscosite-du-glycerol__Q6__004`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__005`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de k.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.

### Fiche `la-viscosite-du-glycerol__Q6__006`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de k.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isolement correct de η.
    → à la place, l'élève commet cette erreur : Place 6πR au numérateur.

### Fiche `la-viscosite-du-glycerol__Q6__007`
Question Q6 (0,5 pt) : Avec k = 6π·η·R, montrer que η = g(m − ρF·VF)/(6π·R·vlim).
Corrigé (pour toi seulement) : 6π·η·R = g(m − ρF·VF)/vlim ⇒ η = g(m − ρF·VF)/(6π·R·vlim).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de k.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de η.
