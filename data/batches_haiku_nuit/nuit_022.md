# Lot 022 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_022.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Contrôle d'un médicament (ibuprofène)
Contexte et données : Boîte d'ibuprofène étiquetée 200 mg. L'ibuprofène possède un groupe carboxyle (acide carboxylique), noté R–COOH. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; C=O acide carboxylique 1 680–1 710 cm^−1 (forte). Le spectre de l'échantillon montre une bande large autour de 3 000 cm^−1 et une bande forte et fine vers 1 700 cm^−1. Protocole : l'ibuprofène d'un comprimé est mis dans une fiole de 100 mL ; on en prélève 20 mL, on ajoute 50 mL d'eau et 5 gouttes de rouge de crésol ; titrage par la soude Cb = 2,5×10^−2 mol/L. M(ibuprofène) = 206,28 g/mol ; pKA = 4,91 ; pH à l'équivalence ≈ 8,1 ; zone de virage du rouge de crésol : 7,2–8,8 ; virage à Vb,eq = 15,5 mL. L'ibuprofène est commercialisé en 100, 200 ou 400 mg.

### Fiche `controle-d-un-medicament__Q2__014`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe carboxyle.
    → à la place, l'élève commet cette erreur : Nomme le groupe « hydroxyle ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Famille des acides carboxyliques.
    → à la place, l'élève commet cette erreur : Famille des alcools ou des cétones.

### Fiche `controle-d-un-medicament__Q2__015`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q2__016`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q2__017`
Question Q2 (0,5 pt) : Identifier le groupe caractéristique de l'ibuprofène et nommer la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe carboxyle (–COOH), famille des acides carboxyliques.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe carboxyle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Famille des acides carboxyliques.

### Fiche `controle-d-un-medicament__Q3__002`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__003`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Attribue la bande large à un O–H d'alcool lié.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__004`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande C=O vers 1 700 cm^−1.
    → à la place, l'élève commet cette erreur : Ne cite qu'une seule bande.

### Fiche `controle-d-un-medicament__Q3__005`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Attribue la bande large à un O–H d'alcool lié.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande C=O vers 1 700 cm^−1.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `controle-d-un-medicament__Q3__006`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__007`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Attribue la bande large à un O–H d'alcool lié.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande C=O vers 1 700 cm^−1.
    → à la place, l'élève commet cette erreur : Ne cite qu'une seule bande.

### Fiche `controle-d-un-medicament__Q3__008`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__009`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande C=O vers 1 700 cm^−1.
    → à la place, l'élève commet cette erreur : Ne cite qu'une seule bande.

### Fiche `controle-d-un-medicament__Q3__010`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__011`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande C=O vers 1 700 cm^−1.
    → à la place, l'élève commet cette erreur : Ne cite qu'une seule bande.

### Fiche `controle-d-un-medicament__Q3__012`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__013`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__014`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__015`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__016`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande C=O vers 1 700 cm^−1.

### Fiche `controle-d-un-medicament__Q3__017`
Question Q3 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'ibuprofène.
Corrigé (pour toi seulement) : Bande large vers 3 000 cm^−1 : O–H d'acide carboxylique ; bande forte et fine vers 1 700 cm^−1 : C=O d'acide carboxylique. Compatible avec le groupe carboxyle de l'ibuprofène.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande C=O vers 1 700 cm^−1.
    → à la place, l'élève commet cette erreur : Ne cite qu'une seule bande.

### Fiche `controle-d-un-medicament__Q5__002`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs R–COOH et HO−.
    → à la place, l'élève commet cette erreur : Fait réagir H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits R–COO− et H2O.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `controle-d-un-medicament__Q5__003`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits R–COO− et H2O.
    → à la place, l'élève commet cette erreur : Produit R–COOH2+.

### Fiche `controle-d-un-medicament__Q5__004`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits R–COO− et H2O.

### Fiche `controle-d-un-medicament__Q5__005`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits R–COO− et H2O.

### Fiche `controle-d-un-medicament__Q5__006`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits R–COO− et H2O.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.

### Fiche `controle-d-un-medicament__Q5__007`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits R–COO− et H2O.

### Fiche `controle-d-un-medicament__Q5__008`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits R–COO− et H2O.

### Fiche `controle-d-un-medicament__Q5__009`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits R–COO− et H2O.

### Fiche `controle-d-un-medicament__Q5__010`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits R–COO− et H2O.
    → à la place, l'élève commet cette erreur : Produit R–COOH2+.

### Fiche `controle-d-un-medicament__Q5__011`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs R–COOH et HO−.
    → à la place, l'élève commet cette erreur : Fait réagir H3O+.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits R–COO− et H2O.

### Fiche `controle-d-un-medicament__Q5__012`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs R–COOH et HO−.
    → à la place, l'élève commet cette erreur : Fait réagir H3O+.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits R–COO− et H2O.

### Fiche `controle-d-un-medicament__Q5__013`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits R–COO− et H2O.

### Fiche `controle-d-un-medicament__Q5__014`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs R–COOH et HO−.
    → à la place, l'élève commet cette erreur : Fait réagir H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits R–COO− et H2O.
    → à la place, l'élève commet cette erreur : Produit R–COOH2+.

### Fiche `controle-d-un-medicament__Q5__015`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits R–COO− et H2O.

### Fiche `controle-d-un-medicament__Q5__016`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs R–COOH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits R–COO− et H2O.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `controle-d-un-medicament__Q5__017`
Question Q5 (0,5 pt) : Écrire la réaction support du titrage (ibuprofène noté R–COOH).
Corrigé (pour toi seulement) : R–COOH(aq) + HO−(aq) → R–COO−(aq) + H2O(ℓ).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs R–COOH et HO−.
    → à la place, l'élève commet cette erreur : Fait réagir H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits R–COO− et H2O.
    → à la place, l'élève commet cette erreur : Produit R–COOH2+.

### Fiche `controle-d-un-medicament__Q6__002`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le virage repère l'équivalence.
    → à la place, l'élève commet cette erreur : Dit qu'il accélère la réaction.

### Fiche `controle-d-un-medicament__Q6__003`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le virage repère l'équivalence.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `controle-d-un-medicament__Q6__004`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le virage repère l'équivalence.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `controle-d-un-medicament__Q6__005`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur différente selon le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le virage repère l'équivalence.

### Fiche `controle-d-un-medicament__Q6__006`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le virage repère l'équivalence.

### Fiche `controle-d-un-medicament__Q6__007`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le virage repère l'équivalence.
    → à la place, l'élève commet cette erreur : Dit qu'il accélère la réaction.

### Fiche `controle-d-un-medicament__Q6__008`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur différente selon le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le virage repère l'équivalence.

### Fiche `controle-d-un-medicament__Q6__009`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur différente selon le pH.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le virage repère l'équivalence.
    → à la place, l'élève commet cette erreur : Dit qu'il accélère la réaction.

### Fiche `controle-d-un-medicament__Q6__010`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le virage repère l'équivalence.
    → à la place, l'élève commet cette erreur : Dit qu'il « neutralise » l'acide.

### Fiche `controle-d-un-medicament__Q6__011`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le virage repère l'équivalence.
    → à la place, l'élève commet cette erreur : Dit qu'il « neutralise » l'acide.

### Fiche `controle-d-un-medicament__Q6__012`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur différente selon le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le virage repère l'équivalence.

### Fiche `controle-d-un-medicament__Q6__013`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le virage repère l'équivalence.

### Fiche `controle-d-un-medicament__Q6__014`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Couleur différente selon le pH.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le virage repère l'équivalence.

### Fiche `controle-d-un-medicament__Q6__015`
Question Q6 (0,5 pt) : Expliquer le rôle du rouge de crésol lors du titrage.
Corrigé (pour toi seulement) : Indicateur coloré acido-basique : son changement de couleur repère l'équivalence (le volume équivalent).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Couleur différente selon le pH.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le virage repère l'équivalence.
