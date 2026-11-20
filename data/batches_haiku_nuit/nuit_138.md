# Lot 138 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_138.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Physique et raccordements routiers
Contexte et données : Une clothoïde raccorde une ligne droite à un arc de cercle : l'accélération y augmente linéairement avec le temps jusqu'à une valeur maximale constante sur l'arc de cercle. Figure 2 : sur la portion rectiligne OP, l'accélération est nulle. Référentiel terrestre galiléen. Véhicule assimilé à un point M, vitesse de norme constante v = 15,0 m/s. Programme Python : lignes 11 et 12, vx.append((x[i+1]-x[i])/dt) et vy.append((y[i+1]-y[i])/dt). Tableau (t en s ; a en m/s²) : 1,50 → 0,1587 ; 3,00 → 0,3218 ; 4,50 → 0,4824 ; 6,00 → 0,6411 ; 7,50 → 0,8070 ; 9,00 → 0,9506. Arc de cercle de centre C et de rayon r = 75,0 m. Forces : poids P, réaction R de la chaussée, frottement f (dans le plan vertical perpendiculaire à la route) ; cinq schémas proposés, seul le schéma 5 montre P et R qui se compensent et f dirigée vers C. Véhicule de 1 200 kg : f maximale de 10 400 N sur chaussée sèche et de 7 200 N sur chaussée humide. Plusieurs panneaux de limitation de vitesse sont proposés.

### Fiche `physique-et-raccordement-routier__Q5__006`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q5__007`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v constante ⇒ dv/dt = 0.
    → à la place, l'élève commet cette erreur : Affirme sans justifier.

### Fiche `physique-et-raccordement-routier__Q5__008`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v constante ⇒ dv/dt = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `physique-et-raccordement-routier__Q5__009`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q5__010`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression générale de a dans Frenet.
    → à la place, l'élève commet cette erreur : Inverse les composantes normale et tangentielle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q5__011`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q5__012`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q5__013`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v constante ⇒ dv/dt = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `physique-et-raccordement-routier__Q5__014`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression générale de a dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q5__015`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v constante ⇒ dv/dt = 0.
    → à la place, l'élève commet cette erreur : Affirme sans justifier.

### Fiche `physique-et-raccordement-routier__Q5__016`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q5__017`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q6__002`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 3,00 m/s².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Longueur 3,0 cm, dirigé vers C.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `physique-et-raccordement-routier__Q6__003`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 3,00 m/s².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__004`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 3,00 m/s².
    → à la place, l'élève commet cette erreur : Calcule v/r = 0,2 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__005`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 3,00 m/s².
    → à la place, l'élève commet cette erreur : Calcule v/r = 0,2 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__006`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 3,00 m/s².
    → à la place, l'élève commet cette erreur : Calcule v/r = 0,2 m/s².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Longueur 3,0 cm, dirigé vers C.
    → à la place, l'élève commet cette erreur : Oriente le vecteur vers l'extérieur du virage.

### Fiche `physique-et-raccordement-routier__Q6__007`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 3,00 m/s².
    → à la place, l'élève commet cette erreur : Calcule v/r = 0,2 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__008`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 3,00 m/s².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Longueur 3,0 cm, dirigé vers C.
    → à la place, l'élève commet cette erreur : Oriente le vecteur vers l'extérieur du virage.

### Fiche `physique-et-raccordement-routier__Q6__009`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 3,00 m/s².
    → à la place, l'élève commet cette erreur : Calcule v/r = 0,2 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__010`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 3,00 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__011`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 3,00 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__012`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 3,00 m/s².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Longueur 3,0 cm, dirigé vers C.
    → à la place, l'élève commet cette erreur : Oriente le vecteur vers l'extérieur du virage.

### Fiche `physique-et-raccordement-routier__Q6__013`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 3,00 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__014`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 3,00 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__015`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 3,00 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__016`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : a = 3,00 m/s².
    → à la place, l'élève commet cette erreur : Calcule v/r = 0,2 m/s².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Longueur 3,0 cm, dirigé vers C.

### Fiche `physique-et-raccordement-routier__Q6__017`
Question Q6 (0,5 pt) : Représenter le vecteur accélération en M à l'échelle 1,0 cm pour 1,0 m/s² (donner sa valeur et sa longueur).
Corrigé (pour toi seulement) : a = v²/r = 15,0²/75,0 = 3,00 m/s² : vecteur de 3,0 cm dirigé de M vers C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 3,00 m/s².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Longueur 3,0 cm, dirigé vers C.
    → à la place, l'élève commet cette erreur : Oriente le vecteur vers l'extérieur du virage.

### Fiche `physique-et-raccordement-routier__Q7__002`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__003`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : somme des forces = m·a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__004`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P et R se compensent, donc f = m·a dirigée vers C.
    → à la place, l'élève commet cette erreur : Pense que f s'oppose au mouvement vers l'extérieur du virage (force « centrifuge »).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__005`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P et R se compensent, donc f = m·a dirigée vers C.
    → à la place, l'élève commet cette erreur : Pense que f s'oppose au mouvement vers l'extérieur du virage (force « centrifuge »).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Schéma 5.
    → à la place, l'élève commet cette erreur : Choisit un schéma où P et R ne se compensent pas.

### Fiche `physique-et-raccordement-routier__Q7__006`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : somme des forces = m·a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P et R se compensent, donc f = m·a dirigée vers C.
    → à la place, l'élève commet cette erreur : Pense que f s'oppose au mouvement vers l'extérieur du virage (force « centrifuge »).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Schéma 5.
    → à la place, l'élève commet cette erreur : Choisit un schéma où P et R ne se compensent pas.

### Fiche `physique-et-raccordement-routier__Q7__007`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : somme des forces = m·a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__008`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__009`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P et R se compensent, donc f = m·a dirigée vers C.
    → à la place, l'élève commet cette erreur : Pense que f s'oppose au mouvement vers l'extérieur du virage (force « centrifuge »).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Schéma 5.
    → à la place, l'élève commet cette erreur : Choisit un schéma où P et R ne se compensent pas.

### Fiche `physique-et-raccordement-routier__Q7__010`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : somme des forces = m·a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__011`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P et R se compensent, donc f = m·a dirigée vers C.
    → à la place, l'élève commet cette erreur : Pense que f s'oppose au mouvement vers l'extérieur du virage (force « centrifuge »).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__012`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : somme des forces = m·a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P et R se compensent, donc f = m·a dirigée vers C.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Schéma 5.
    → à la place, l'élève commet cette erreur : Choisit un schéma où P et R ne se compensent pas.

### Fiche `physique-et-raccordement-routier__Q7__013`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Schéma 5.
    → à la place, l'élève commet cette erreur : Choisit un schéma où P et R ne se compensent pas.

### Fiche `physique-et-raccordement-routier__Q7__014`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : somme des forces = m·a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__015`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : somme des forces = m·a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Schéma 5.
    → à la place, l'élève commet cette erreur : Choisit un schéma où P et R ne se compensent pas.

### Fiche `physique-et-raccordement-routier__Q7__016`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__017`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton : somme des forces = m·a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P et R se compensent, donc f = m·a dirigée vers C.
    → à la place, l'élève commet cette erreur : Pense que f s'oppose au mouvement vers l'extérieur du virage (force « centrifuge »).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Schéma 5.
    → à la place, l'élève commet cette erreur : Choisit un schéma où P et R ne se compensent pas.

### Fiche `physique-et-raccordement-routier__Q8__002`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition m·v²/r ≤ fmax.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion m/s → km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `physique-et-raccordement-routier__Q8__003`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion m/s → km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
    → à la place, l'élève commet cette erreur : Choisit d'après la chaussée sèche (90 km/h).

### Fiche `physique-et-raccordement-routier__Q8__004`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).

### Fiche `physique-et-raccordement-routier__Q8__005`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).

### Fiche `physique-et-raccordement-routier__Q8__006`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition m·v²/r ≤ fmax.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
    → à la place, l'élève commet cette erreur : Choisit d'après la chaussée sèche (90 km/h).

### Fiche `physique-et-raccordement-routier__Q8__007`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition m·v²/r ≤ fmax.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
