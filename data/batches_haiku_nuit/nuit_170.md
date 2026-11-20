# Lot 170 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_170.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Une batterie comestible
Contexte et données : Pile comestible : électrode CA/R recouverte de 0,75 mg de riboflavine R (C17H20N4O6, M = 376,36 g/mol ; couple C17H18N4O6/C17H20N4O6) et électrode CA/Q recouverte de 0,60 mg de quercétine Q (C15H10O7, M = 302,24 g/mol ; couple C15H10O7/C15H12O7). Séparateur : film d'algue Nori imbibé d'une solution d'hydrogénosulfate de sodium. Fonctionnement : 0,65 V, 48 µA pendant Δt = 12 min. NA = 6,02×10^23 mol^−1 ; e = 1,6×10^−19 C ; F = 96 500 C/mol. À l'électrode de quercétine : C15H10O7 + 2H+ + 2e− = C15H12O7. Figure 2 : courbe a croissante, courbe b décroissante (tension en fonction du temps). Figure 3 : capacité de la pile comestible ≈ 10 µAh. Figure 4 : pile NiMH de 1,2 V et 0,048 Wh.

### Fiche `une-batterie-comestible__Q5__006`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__007`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions µA → A et min → s.
    → à la place, l'élève commet cette erreur : Garde Δt en minutes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__008`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__009`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__010`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions µA → A et min → s.
    → à la place, l'élève commet cette erreur : Garde Δt en minutes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__011`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions µA → A et min → s.
    → à la place, l'élève commet cette erreur : Garde Δt en minutes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q ≈ 3,5×10^−2 C.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `une-batterie-comestible__Q5__012`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions µA → A et min → s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__013`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q ≈ 3,5×10^−2 C.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `une-batterie-comestible__Q5__014`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__015`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q ≈ 3,5×10^−2 C.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `une-batterie-comestible__Q5__016`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q5__017`
Question Q5 (0,5 pt) : Déterminer la charge électrique Q délivrée pendant 12 min.
Corrigé (pour toi seulement) : Q = I·Δt = 48×10^−6×720 ≈ 3,5×10^−2 C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions µA → A et min → s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q ≈ 3,5×10^−2 C.

### Fiche `une-batterie-comestible__Q6__002`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne = Q/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,6×10^−7 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `une-batterie-comestible__Q6__003`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne = Q/F.
    → à la place, l'élève commet cette erreur : ne = Q·F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,6×10^−7 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `une-batterie-comestible__Q6__004`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne = Q/F.
    → à la place, l'élève commet cette erreur : ne = Q/e (nombre d'électrons, pas une quantité de matière).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__005`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__006`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__007`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne = Q/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__008`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne = Q/F.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,6×10^−7 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `une-batterie-comestible__Q6__009`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne = Q/F.
    → à la place, l'élève commet cette erreur : ne = Q·F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__010`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne = Q/F.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__011`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ne = Q/F.
    → à la place, l'élève commet cette erreur : ne = Q/e (nombre d'électrons, pas une quantité de matière).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,6×10^−7 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `une-batterie-comestible__Q6__012`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__013`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__014`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne = Q/F.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,6×10^−7 mol.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `une-batterie-comestible__Q6__015`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__016`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q6__017`
Question Q6 (0,5 pt) : En déduire que la quantité d'électrons échangés vaut ne = 3,6×10^−7 mol.
Corrigé (pour toi seulement) : Q = ne·F ⇒ ne = Q/F = 3,5×10^−2/96 500 ≈ 3,6×10^−7 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ne = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,6×10^−7 mol.

### Fiche `une-batterie-comestible__Q7__002`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__003`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__004`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__005`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) consommée = ne/2.
    → à la place, l'élève commet cette erreur : Prend n(Q) = ne (18 %).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__006`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__007`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9 %, donc pas déchargée.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `une-batterie-comestible__Q7__008`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__009`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) consommée = ne/2.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__010`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) consommée = ne/2.
    → à la place, l'élève commet cette erreur : Prend n(Q) = ne (18 %).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
    → à la place, l'élève commet cette erreur : Masse laissée en mg.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__011`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__012`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__013`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) consommée = ne/2.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__014`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) consommée = ne/2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
    → à la place, l'élève commet cette erreur : Masse laissée en mg.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9 %, donc pas déchargée.
    → à la place, l'élève commet cette erreur : Conclut « déchargée ».

### Fiche `une-batterie-comestible__Q7__015`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) consommée = ne/2.
    → à la place, l'élève commet cette erreur : Prend n(Q) = ne (18 %).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
    → à la place, l'élève commet cette erreur : Masse laissée en mg.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q7__016`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) consommée = ne/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 9 %, donc pas déchargée.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `une-batterie-comestible__Q7__017`
Question Q7 (0,75 pt) : Indiquer si la demi-pile est déchargée au bout de 12 min en calculant le pourcentage de quercétine consommée.
Corrigé (pour toi seulement) : n(Q) consommée = ne/2 = 1,8×10^−7 mol ; n(Q) initiale = 0,60×10^−3/302,24 ≈ 2,0×10^−6 mol ; pourcentage ≈ 9 % : la demi-pile n'est pas déchargée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) consommée = ne/2.
    → à la place, l'élève commet cette erreur : Prend n(Q) = ne (18 %).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Q) initiale ≈ 2,0×10^−6 mol (mg → g).
    → à la place, l'élève commet cette erreur : Masse laissée en mg.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 9 %, donc pas déchargée.

### Fiche `une-batterie-comestible__Q8__002`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Pas d'explication.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe a.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `une-batterie-comestible__Q8__003`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La tension augmente pendant la charge.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q8__004`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La tension augmente pendant la charge.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q8__005`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
    → à la place, l'élève commet cette erreur : Pas d'explication.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Courbe a.

### Fiche `une-batterie-comestible__Q8__006`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La tension augmente pendant la charge.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe a.
    → à la place, l'élève commet cette erreur : Choisit la courbe b.

### Fiche `une-batterie-comestible__Q8__007`
Question Q8 (0,5 pt) : Indiquer la courbe qui représente la charge de la batterie (figure 2). Expliquer.
Corrigé (pour toi seulement) : Lors de la charge, la tension aux bornes augmente (elle diminue lors de la décharge) : courbe a, croissante.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La tension augmente pendant la charge.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Courbe a.
