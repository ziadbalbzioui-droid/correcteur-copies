# Lot 064 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_064.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : L'odeur de jasmin
Contexte et données : Synthèse de l'éthanoate de benzyle (C9H10O2, ester) : C2H4O2 + C7H8O ⇄ C9H10O2 + H2O. Données : acide éthanoïque ρ = 1,05 g/mL, M = 60,1 g/mol ; alcool benzylique ρ = 1,04 g/mL, M = 108 g/mol ; ester ρ = 1,05 g/mL, M = 150 g/mol. Protocole : mélange contenant 75 % en volume d'alcool benzylique et 25 % d'acide éthanoïque, avec de l'acide sulfurique (catalyseur) ; 8 tubes de V = 2,0 mL dans un bain thermostaté ; à chaque date, le contenu d'un tube est versé dans de l'eau distillée glacée (étape C), puis l'acide restant est dosé par la soude à 0,20 mol/L. Tableau (t en min → n_ac en mmol) : 2,0 → 6,1 ; 5,5 → 4,1 ; 10,5 → 3,6 ; 15 → 3,3 ; 20 → 3,2 ; 30 → 3,1 ; 40 → 3,0 ; 60 → 2,9. Programme Python : ligne 7 n_0ac = 0.0087 ; ligne 18 à compléter (calcul de n_EB[i]). Courbe en annexe : n_EB tend vers 5,8 mmol ; n_EB = 2,9 mmol vers t ≈ 2 min ; la tangente à l'origine passe par le point M (3 min ; 0,0045 mol). À t = 20 min, v = 6,7×10^−3 mol·L^−1·min^−1. Alcool en excès, rendement de 67 %.

### Fiche `l-odeur-de-jasmin__Q7__002`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__003`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__004`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v_EB = (1/V)·dn_EB/dt.
    → à la place, l'élève commet cette erreur : v = V·dn/dt.

### Fiche `l-odeur-de-jasmin__Q7__005`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__006`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__007`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v_EB = (1/V)·dn_EB/dt.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `l-odeur-de-jasmin__Q7__008`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v_EB = (1/V)·dn_EB/dt.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `l-odeur-de-jasmin__Q7__009`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__010`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v_EB = (1/V)·dn_EB/dt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `l-odeur-de-jasmin__Q7__011`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__012`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__013`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__014`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__015`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v_EB = (1/V)·dn_EB/dt.

### Fiche `l-odeur-de-jasmin__Q7__016`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v_EB = (1/V)·dn_EB/dt.
    → à la place, l'élève commet cette erreur : Signe moins (formule de disparition).

### Fiche `l-odeur-de-jasmin__Q7__017`
Question Q7 (0,25 pt) : Exprimer la vitesse volumique d'apparition de l'ester en fonction de V et de dn_EB/dt.
Corrigé (pour toi seulement) : v_EB = (1/V)·dn_EB/dt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v_EB = (1/V)·dn_EB/dt.
    → à la place, l'élève commet cette erreur : Signe moins (formule de disparition).

### Fiche `l-odeur-de-jasmin__Q8__002`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.

### Fiche `l-odeur-de-jasmin__Q8__003`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `l-odeur-de-jasmin__Q8__004`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `l-odeur-de-jasmin__Q8__005`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.

### Fiche `l-odeur-de-jasmin__Q8__006`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `l-odeur-de-jasmin__Q8__007`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.

### Fiche `l-odeur-de-jasmin__Q8__008`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Garde V en mL.

### Fiche `l-odeur-de-jasmin__Q8__009`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.

### Fiche `l-odeur-de-jasmin__Q8__010`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Garde V en mL.

### Fiche `l-odeur-de-jasmin__Q8__011`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Oublie de diviser par V.

### Fiche `l-odeur-de-jasmin__Q8__012`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Garde V en mL.

### Fiche `l-odeur-de-jasmin__Q8__013`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Oublie de diviser par V.

### Fiche `l-odeur-de-jasmin__Q8__014`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `l-odeur-de-jasmin__Q8__015`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.

### Fiche `l-odeur-de-jasmin__Q8__016`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Oublie de diviser par V.

### Fiche `l-odeur-de-jasmin__Q8__017`
Question Q8 (0,5 pt) : Estimer la vitesse volumique d'apparition à t = 0 à l'aide de la tangente à l'origine.
Corrigé (pour toi seulement) : Pente de la tangente : (0,0045 − 0)/(3 − 0) = 1,5×10^−3 mol/min ; v = pente/V = 1,5×10^−3/2,0×10^−3 L ≈ 0,75 mol·L^−1·min^−1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coefficient directeur de la tangente à l'origine ≈ 1,5×10^−3 mol/min.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Division par V = 2,0×10^−3 L : ≈ 0,75 mol·L^−1·min^−1.
    → à la place, l'élève commet cette erreur : Oublie de diviser par V.

### Fiche `l-odeur-de-jasmin__Q9__002`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur : concentration des réactifs.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__003`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur : concentration des réactifs.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `l-odeur-de-jasmin__Q9__004`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur : concentration des réactifs.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__005`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur : concentration des réactifs.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__006`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur : concentration des réactifs.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `l-odeur-de-jasmin__Q9__007`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
    → à la place, l'élève commet cette erreur : Cite la température (pourtant constante, bain thermostaté).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__008`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__009`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
    → à la place, l'élève commet cette erreur : Cite la température (pourtant constante, bain thermostaté).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__010`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `l-odeur-de-jasmin__Q9__011`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur : concentration des réactifs.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `l-odeur-de-jasmin__Q9__012`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__013`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `l-odeur-de-jasmin__Q9__014`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__015`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
    → à la place, l'élève commet cette erreur : Cite la température (pourtant constante, bain thermostaté).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__016`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
    → à la place, l'élève commet cette erreur : Cite le catalyseur qui « s'use ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les réactifs sont consommés, donc la vitesse diminue.

### Fiche `l-odeur-de-jasmin__Q9__017`
Question Q9 (0,5 pt) : Identifier un facteur cinétique responsable de l'évolution de la vitesse (0,75 à t = 0, 6,7×10^−3 à 20 min).
Corrigé (pour toi seulement) : La concentration des réactifs diminue au cours de la réaction, donc la vitesse diminue.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur : concentration des réactifs.
    → à la place, l'élève commet cette erreur : Cite la température (pourtant constante, bain thermostaté).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Les réactifs sont consommés, donc la vitesse diminue.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

---
## Exercice : La couleur des scarabées
Contexte et données : Carapace formée de couches transparentes alternées d'indice fort et faible, d'épaisseur e. On ne considère que l'interférence entre les deux premiers rayons réfléchis. nfort = 1,7. Différence de chemin optique (incidence normale) : δ = 2·nfort·e − λ/2. Compatibilité : |x − xref|/u(x). Couleurs : 470 nm bleu ; 530 nm vert ; 590 nm jaune ; 750 nm rouge. On prend l'ordre k = 0. Figure 3 (scarabée vert) : 9 couches s'étendent sur d = 1,9 cm, et l'échelle de 1 µm mesure 2,6 cm. Programme Python : la ligne 8 tire aléatoirement d dans un intervalle (rd.uniform(a, b, Nsim), en cm) ; la ligne 11 calcule e en multipliant par 1 000 un résultat en µm ; sortie : u(e) = 2,557… nm et e_moyen = 75,48… nm. Figure 5, zone 2 : 9 couches sur 1,9 cm, avec une échelle de 1 µm mesurant 1,8 cm.

### Fiche `la-couleur-des-scarabees__Q1__002`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.

### Fiche `la-couleur-des-scarabees__Q1__003`
Question Q1 (0,25 pt) : Rappeler la condition d'interférences constructives entre deux ondes issues d'une même source.
Corrigé (pour toi seulement) : δ = k·λ, k entier.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : δ = k·λ.
