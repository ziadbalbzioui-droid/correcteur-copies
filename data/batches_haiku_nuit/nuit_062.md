# Lot 062 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_062.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `l-odeur-de-jasmin__Q10__014`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).

### Fiche `l-odeur-de-jasmin__Q10__015`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).
    → à la place, l'élève commet cette erreur : Ajouter plus de catalyseur.

### Fiche `l-odeur-de-jasmin__Q10__016`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `l-odeur-de-jasmin__Q10__017`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).
    → à la place, l'élève commet cette erreur : Mettre encore plus d'alcool alors qu'il est déjà en excès, sans justification.

### Fiche `l-odeur-de-jasmin__Q1__002`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester → famille des esters.
    → à la place, l'élève commet cette erreur : Répond « cétone ».

### Fiche `l-odeur-de-jasmin__Q1__003`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester → famille des esters.
    → à la place, l'élève commet cette erreur : Répond « acide carboxylique ».

### Fiche `l-odeur-de-jasmin__Q1__004`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester → famille des esters.
    → à la place, l'élève commet cette erreur : Répond « acide carboxylique ».

### Fiche `l-odeur-de-jasmin__Q1__005`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q1__006`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q1__007`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester → famille des esters.
    → à la place, l'élève commet cette erreur : Répond « cétone ».

### Fiche `l-odeur-de-jasmin__Q1__008`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q1__009`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q1__010`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q1__011`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q1__012`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester → famille des esters.
    → à la place, l'élève commet cette erreur : Répond « cétone ».

### Fiche `l-odeur-de-jasmin__Q1__013`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q1__014`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester → famille des esters.
    → à la place, l'élève commet cette erreur : Répond « acide carboxylique ».

### Fiche `l-odeur-de-jasmin__Q1__015`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Groupe ester → famille des esters.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `l-odeur-de-jasmin__Q1__016`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q1__017`
Question Q1 (0,25 pt) : Indiquer le groupe caractéristique de l'éthanoate de benzyle et la famille fonctionnelle associée.
Corrigé (pour toi seulement) : Groupe ester (–COO–), famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe ester → famille des esters.

### Fiche `l-odeur-de-jasmin__Q2__002`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__003`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__004`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__005`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par les facteurs cinétiques (température, dilution).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `l-odeur-de-jasmin__Q2__006`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__007`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__008`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__009`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par les facteurs cinétiques (température, dilution).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `l-odeur-de-jasmin__Q2__010`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__011`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__012`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__013`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stopper (ou fortement ralentir) la réaction à la date t.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par les facteurs cinétiques (température, dilution).
    → à la place, l'élève commet cette erreur : Pas de justification cinétique.

### Fiche `l-odeur-de-jasmin__Q2__014`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stopper (ou fortement ralentir) la réaction à la date t.
    → à la place, l'élève commet cette erreur : Dit que l'eau sert à dissoudre l'ester.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__015`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par les facteurs cinétiques (température, dilution).

### Fiche `l-odeur-de-jasmin__Q2__016`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par les facteurs cinétiques (température, dilution).
    → à la place, l'élève commet cette erreur : Pas de justification cinétique.

### Fiche `l-odeur-de-jasmin__Q2__017`
Question Q2 (0,5 pt) : Identifier le rôle de l'étape C (versement dans l'eau glacée).
Corrigé (pour toi seulement) : Bloquer l'évolution du système (trempe) à la date choisie : baisse de température et dilution, deux facteurs cinétiques.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stopper (ou fortement ralentir) la réaction à la date t.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification par les facteurs cinétiques (température, dilution).
    → à la place, l'élève commet cette erreur : Pas de justification cinétique.

### Fiche `l-odeur-de-jasmin__Q3__002`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q3__003`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q3__004`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n0,ac − n_ac(t), d'où la relation.
    → à la place, l'élève commet cette erreur : Écrit n_ac(t) = n0,ac + n_EB(t).

### Fiche `l-odeur-de-jasmin__Q3__005`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n0,ac − n_ac(t), d'où la relation.
    → à la place, l'élève commet cette erreur : Écrit n_ac(t) = n0,ac + n_EB(t).

### Fiche `l-odeur-de-jasmin__Q3__006`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n_EB formé (coefficients 1:1).
    → à la place, l'élève commet cette erreur : Recopie la relation sans la justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n0,ac − n_ac(t), d'où la relation.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `l-odeur-de-jasmin__Q3__007`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n0,ac − n_ac(t), d'où la relation.
    → à la place, l'élève commet cette erreur : Écrit n_ac(t) = n0,ac + n_EB(t).

### Fiche `l-odeur-de-jasmin__Q3__008`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n_EB formé (coefficients 1:1).
    → à la place, l'élève commet cette erreur : Recopie la relation sans la justifier.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n0,ac − n_ac(t), d'où la relation.
    → à la place, l'élève commet cette erreur : Écrit n_ac(t) = n0,ac + n_EB(t).

### Fiche `l-odeur-de-jasmin__Q3__009`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n_EB formé (coefficients 1:1).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q3__010`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q3__011`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q3__012`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q3__013`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q3__014`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.

### Fiche `l-odeur-de-jasmin__Q3__015`
Question Q3 (0,5 pt) : Établir que n_ac(t) = n0,ac − n_EB(t).
Corrigé (pour toi seulement) : Stœchiométrie 1:1 : n_ac consommé = n_EB formé. Or n_ac consommé = n0,ac − n_ac(t). Donc n_ac(t) = n0,ac − n_EB(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n_EB formé (coefficients 1:1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n_ac consommé = n0,ac − n_ac(t), d'où la relation.
