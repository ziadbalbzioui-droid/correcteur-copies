# Lot 161 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_161.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Traitement de surface d'une pièce de jeu d'échecs
Contexte et données : Anodisation de l'aluminium en alumine Al2O3 dans un bain d'acide sulfurique. Acide sulfurique commercial : M = 98,1 g/mol, densité 1,83, titre massique 98 %, pictogramme « corrosif ». M(Al2O3) = 102 g/mol ; ρeau = 1,0 kg/L ; couples Al2O3/Al, H+/H2, O2/H2O ; F = 96 500 C/mol ; anode = électrode siège d'une oxydation, cathode = siège d'une réduction. La pièce est l'anode, la cathode est en graphite. Électrolyse : 40 min à I = 0,55 A. Coloration possible si l'épaisseur d'alumine est d'au moins 15 µm ; ρalumine = 3,97 g/cm³ ; masse théorique d'alumine 0,23 g ; surface de la pièce 25 cm² ; épaisseur réelle ≈ 19 µm.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__004`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__005`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec le facteur 3 et simplification.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__006`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__007`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec le facteur 3 et simplification.
    → à la place, l'élève commet cette erreur : Additionne sans égaliser les électrons.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__008`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__009`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__010`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__011`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__012`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__013`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__014`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__015`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__016`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec le facteur 3 et simplification.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q6__017`
Question Q6 (0,25 pt) : En déduire l'équation 2Al + 3H2O → Al2O3 + 3H2.
Corrigé (pour toi seulement) : Demi-équation de l'aluminium + 3×(2H+ + 2e− = H2) : les 6 e− et les 6 H+ se simplifient.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec le facteur 3 et simplification.
    → à la place, l'élève commet cette erreur : Additionne sans égaliser les électrons.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__002`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Al2O3) = n(e−)/6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__003`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Utilise n(Al2O3) = n(e−)/2 ou /3.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = 2 400 s.
    → à la place, l'élève commet cette erreur : Δt = 40 (minutes).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,23 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__004`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Al2O3) = n(e−)/6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = 2 400 s.
    → à la place, l'élève commet cette erreur : Δt = 40 (minutes).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__005`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Utilise n(Al2O3) = n(e−)/2 ou /3.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,23 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__006`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Al2O3) = n(e−)/6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = 2 400 s.
    → à la place, l'élève commet cette erreur : Δt = 40 (minutes).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__007`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Al2O3) = n(e−)/6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = 2 400 s.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,23 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__008`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Utilise n(Al2O3) = n(e−)/2 ou /3.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,23 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__009`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Utilise n(Al2O3) = n(e−)/2 ou /3.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,23 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__010`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = 2 400 s.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,23 g.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__011`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Utilise n(Al2O3) = n(e−)/2 ou /3.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__012`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__013`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = 2 400 s.
    → à la place, l'élève commet cette erreur : Δt = 40 (minutes).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__014`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = 2 400 s.
    → à la place, l'élève commet cette erreur : Δt = 40 (minutes).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,23 g.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__015`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Al2O3) = n(e−)/6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = 2 400 s.
    → à la place, l'élève commet cette erreur : Δt = 40 (minutes).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__016`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 0,23 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__017`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Al2O3) = n(e−)/6.
    → à la place, l'élève commet cette erreur : Utilise n(Al2O3) = n(e−)/2 ou /3.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__002`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 23 µm (conversions).
    → à la place, l'élève commet cette erreur : Conversion cm → µm fausse.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__003`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 23 µm (conversions).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__004`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__005`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__006`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 15 µm : possible.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__007`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__008`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__009`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 15 µm : possible.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__010`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 23 µm (conversions).
    → à la place, l'élève commet cette erreur : Conversion cm → µm fausse.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__011`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 23 µm (conversions).
    → à la place, l'élève commet cette erreur : Conversion cm → µm fausse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 15 µm : possible.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__012`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 23 µm (conversions).
    → à la place, l'élève commet cette erreur : Conversion cm → µm fausse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 15 µm : possible.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__013`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 23 µm (conversions).
    → à la place, l'élève commet cette erreur : Conversion cm → µm fausse.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__014`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 15 µm : possible.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__015`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__016`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 23 µm (conversions).
    → à la place, l'élève commet cette erreur : Conversion cm → µm fausse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 15 µm : possible.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__017`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : e ≈ 23 µm (conversions).
    → à la place, l'élève commet cette erreur : Conversion cm → µm fausse.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 15 µm : possible.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

---
## Exercice : Traitement des eaux d'un bassin d'orage
Contexte et données : Bouée instrumentée : son immersion ne doit pas dépasser 20 % de son volume. Vbouée = 6,7×10^−3 m³ ; m = 1,0 kg ; ρeau = 1,00×10^3 kg/m³ ; g = 9,81 N/kg ; A = ρf·Vf·g. Taux de dioxygène normal : 6 à 8 mg/L ; le taux est descendu à 4 mg/L. Aérateur à jet : conduite horizontale qui se rétrécit, dA = 55 mm, dB = 33 mm, vA = 5,6 m/s. Veau du bassin = 172 m³. Bernoulli : p + ½ρv² + ρgz = constante ; eau incompressible, régime permanent. Propositions pour le débit : DV = v/S ; DV = S·v ; DV = v²·S. L'eau doit être évacuée en moins de 2 h ; l'aérateur fait assimiler 6 mg de dioxygène par litre d'eau brassé.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__002`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion m³ → L et m = 344 g.
    → à la place, l'élève commet cette erreur : Oublie la conversion m³ → L.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__003`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__004`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Utilise 6 mg/L au lieu de 2 mg/L (1 032 g).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__005`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmentation nécessaire : 6 − 4 = 2 mg/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion m³ → L et m = 344 g.
