# Lot 063 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_063.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `l-odeur-de-jasmin__Q3__016`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n_EB formé (coefficients 1:1).
    → à la place, l'élève commet cette erreur : Recopie la relation sans la justifier.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q3__017`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n_EB formé (coefficients 1:1).
    → à la place, l'élève commet cette erreur : Recopie la relation sans la justifier.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q4__002`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : n0,ac = n_ac(60 min) + n_EB(60 min) = 2,9 + 5,8 = 8,7 mmol.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_ac = 25 % de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__003`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_ac = 25 % de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__004`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_ac = 25 % de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__005`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_ac = 25 % de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prend V = 2,0 mL d'acide (n ≈ 0,035 mol).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M ≈ 8,7×10^−3 mol.
    → à la place, l'élève commet cette erreur : Utilise la masse molaire de l'alcool.

### Fiche `l-odeur-de-jasmin__Q4__006`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_ac = 25 % de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__007`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_ac = 25 % de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prend V = 2,0 mL d'acide (n ≈ 0,035 mol).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__008`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_ac = 25 % de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prend V = 2,0 mL d'acide (n ≈ 0,035 mol).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M ≈ 8,7×10^−3 mol.
    → à la place, l'élève commet cette erreur : Utilise la masse molaire de l'alcool.

### Fiche `l-odeur-de-jasmin__Q4__009`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_ac = 25 % de 2,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__010`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_ac = 25 % de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__011`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_ac = 25 % de 2,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M ≈ 8,7×10^−3 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `l-odeur-de-jasmin__Q4__012`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_ac = 25 % de 2,0 mL.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__013`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_ac = 25 % de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prend V = 2,0 mL d'acide (n ≈ 0,035 mol).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__014`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_ac = 25 % de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prend V = 2,0 mL d'acide (n ≈ 0,035 mol).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = ρ·V/M ≈ 8,7×10^−3 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `l-odeur-de-jasmin__Q4__015`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_ac = 25 % de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__016`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V_ac = 25 % de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prend V = 2,0 mL d'acide (n ≈ 0,035 mol).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q4__017`
Question Q4 (0,5 pt) : Retrouver par un calcul la valeur n_0ac = 0,0087 mol de la ligne 7 du programme.
Corrigé (pour toi seulement) : V_ac = 0,25×2,0 = 0,50 mL ; n = ρ·V/M = 1,05×0,50/60,1 ≈ 8,7×10^−3 mol.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V_ac = 25 % de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = ρ·V/M ≈ 8,7×10^−3 mol.

### Fiche `l-odeur-de-jasmin__Q5__002`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__003`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_EB[i] = n_0ac - n_ac[i].
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `l-odeur-de-jasmin__Q5__004`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_EB[i] = n_0ac - n_ac[i].
    → à la place, l'élève commet cette erreur : n_EB[i] = n_ac[i] - n_0ac.

### Fiche `l-odeur-de-jasmin__Q5__005`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__006`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__007`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__008`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_EB[i] = n_0ac - n_ac[i].
    → à la place, l'élève commet cette erreur : n_EB[i] = n_ac[i] - n_0ac.

### Fiche `l-odeur-de-jasmin__Q5__009`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__010`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__011`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__012`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__013`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_EB[i] = n_0ac - n_ac[i].
    → à la place, l'élève commet cette erreur : n_EB[i] = n_ac[i] - n_0ac.

### Fiche `l-odeur-de-jasmin__Q5__014`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__015`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_EB[i] = n_0ac - n_ac[i].
    → à la place, l'élève commet cette erreur : n_EB[i] = n_ac[i] - n_0ac.

### Fiche `l-odeur-de-jasmin__Q5__016`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q5__017`
Question Q5 (0,25 pt) : Compléter la ligne 18 du programme (calcul de n_EB[i]).
Corrigé (pour toi seulement) : n_EB[i] = n_0ac - n_ac[i]
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_EB[i] = n_0ac - n_ac[i].

### Fiche `l-odeur-de-jasmin__Q6__002`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : x(t1/2) = xf/2.
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale de la réaction ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Prend xmax/2 au lieu de xf/2.

### Fiche `l-odeur-de-jasmin__Q6__003`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : x(t1/2) = xf/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.

### Fiche `l-odeur-de-jasmin__Q6__004`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : x(t1/2) = xf/2.
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale de la réaction ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.

### Fiche `l-odeur-de-jasmin__Q6__005`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : x(t1/2) = xf/2.
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale de la réaction ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Prend xmax/2 au lieu de xf/2.

### Fiche `l-odeur-de-jasmin__Q6__006`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : x(t1/2) = xf/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Prend xmax/2 au lieu de xf/2.

### Fiche `l-odeur-de-jasmin__Q6__007`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : x(t1/2) = xf/2.
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale de la réaction ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Prend xmax/2 au lieu de xf/2.

### Fiche `l-odeur-de-jasmin__Q6__008`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : x(t1/2) = xf/2.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `l-odeur-de-jasmin__Q6__009`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : x(t1/2) = xf/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.

### Fiche `l-odeur-de-jasmin__Q6__010`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : x(t1/2) = xf/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.

### Fiche `l-odeur-de-jasmin__Q6__011`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : x(t1/2) = xf/2.
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale de la réaction ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Prend xmax/2 au lieu de xf/2.

### Fiche `l-odeur-de-jasmin__Q6__012`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : x(t1/2) = xf/2.
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale de la réaction ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.

### Fiche `l-odeur-de-jasmin__Q6__013`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : x(t1/2) = xf/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.

### Fiche `l-odeur-de-jasmin__Q6__014`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : x(t1/2) = xf/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.

### Fiche `l-odeur-de-jasmin__Q6__015`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : x(t1/2) = xf/2.
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale de la réaction ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `l-odeur-de-jasmin__Q6__016`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : x(t1/2) = xf/2.
    → à la place, l'élève commet cette erreur : « Moitié de la durée totale de la réaction ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Prend xmax/2 au lieu de xf/2.

### Fiche `l-odeur-de-jasmin__Q6__017`
Question Q6 (0,5 pt) : Définir le temps de demi-réaction et estimer sa valeur, en expliquant la méthode.
Corrigé (pour toi seulement) : Durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale. n_EB final ≈ 5,8 mmol ; la courbe atteint 2,9 mmol à t1/2 ≈ 2 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : x(t1/2) = xf/2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode (xf/2 = 2,9 mmol) et t1/2 ≈ 2 min.
    → à la place, l'élève commet cette erreur : Prend xmax/2 au lieu de xf/2.
