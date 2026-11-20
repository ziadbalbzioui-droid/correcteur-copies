# Lot 129 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_129.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Mouvement sur un plan incliné
Contexte et données : Mobile sur un plan incliné à θ = 30°, mouvement rectiligne selon Ox (axe le long du plan), référentiel terrestre galiléen, départ de O sans vitesse ; frottements non pris en compte dans le modèle. m = 0,275 kg ; g = 9,80 m/s². Modèle : ax = 4,92 m/s², ay = 0 ; vx = ax·t ; x = ½·ax·t². Mesures : figure 3a, x(0,3 s) ≈ 0,18 m ; figure 3b, v(t) est une droite passant par l'origine, avec v ≈ 1,9 m/s à t = 0,40 s.

### Fiche `mouvement-sur-un-plan-incline__Q7__004`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 4,8 vs 4,92.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__005`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 4,8 vs 4,92.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__006`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 4,8 vs 4,92.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__007`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__008`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__009`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 4,8 vs 4,92.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements.
    → à la place, l'élève commet cette erreur : Explique par la masse du mobile.

### Fiche `mouvement-sur-un-plan-incline__Q7__010`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__011`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas exactement la même valeur.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__012`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 4,8 vs 4,92.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__013`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas exactement la même valeur.
    → à la place, l'élève commet cette erreur : Affirme que c'est exactement la même valeur.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements.
    → à la place, l'élève commet cette erreur : Explique par la masse du mobile.

### Fiche `mouvement-sur-un-plan-incline__Q7__014`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__015`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas exactement la même valeur.
    → à la place, l'élève commet cette erreur : Affirme que c'est exactement la même valeur.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Explication par les frottements.
    → à la place, l'élève commet cette erreur : Explique par la masse du mobile.

### Fiche `mouvement-sur-un-plan-incline__Q7__016`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 4,8 vs 4,92.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas exactement la même valeur.
    → à la place, l'élève commet cette erreur : Affirme que c'est exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

### Fiche `mouvement-sur-un-plan-incline__Q7__017`
Question Q7 (0,75 pt) : La valeur obtenue est-elle exactement celle du modèle ? Sinon, proposer une explication.
Corrigé (pour toi seulement) : 4,8 < 4,92 m/s² : proche mais plus faible, ce qui confirme des frottements non totalement négligeables.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison 4,8 vs 4,92.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas exactement la même valeur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Explication par les frottements.

---
## Exercice : Ne jamais mélanger eau de Javel et acide
Contexte et données : Eau de Javel : pH entre 11,5 et 12,5 ; couple HClO/ClO−, pKA = 7,5 ; C0(ClO−) = 0,40 mol/L. Mélange de 1 L d'eau de Javel et de 1 L d'acide chlorhydrique : solution Sm de pH ≈ 0. Couples HClO/Cl2 (HClO oxydant) et Cl2/Cl− (Cl− réducteur). Réaction : Cl− + HClO + H3O+ ⇄ Cl2(g) + 2H2O, supposée totale, HClO limitant (0,40 mol). Vm(Cl2) = 24 L/mol à 20 °C sous 1 atm. Acide chlorhydrique commercial : M(HCl) = 36,5 g/mol, w = 23 %, ρ = 1 120,0 g/L. Titrage : solution S = acide commercial dilué 500 fois (1,0 L) ; VS = 20,0 mL titrés par la soude Cb = 2,0×10^−2 mol/L ; document 2 : maximum de dpH/dVb à Véq = 14,0 mL. Dégradation de l'eau de Javel : 2ClO− + 2H2O → 2Cl− + O2 + 2H2O ; « à conserver au frais ». Document 3 : C(ClO−) décroît depuis 0,40 mol/L ; à 30 °C, C = 0,20 mol/L au bout d'environ 100 jours ; la décroissance est plus rapide à 35 °C et plus lente à 20 °C ; à 20 °C, après 540 jours, C ≈ 0,05 mol/L. La bouteille de l'étudiant était ouverte depuis 18 mois à 20 °C.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__002`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,0 mL.
    → à la place, l'élève commet cette erreur : Erreur de conversion (0,2 mL).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__003`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : VA = V/500.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,0 mL.
    → à la place, l'élève commet cette erreur : Erreur de conversion (0,2 mL).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__004`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : VA = V/500.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,0 mL.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__005`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : VA = V/500.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__006`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__007`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__008`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : VA = V/500.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__009`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : VA = V/500.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,0 mL.
    → à la place, l'élève commet cette erreur : Erreur de conversion (0,2 mL).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__010`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__011`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,0 mL.
    → à la place, l'élève commet cette erreur : Erreur de conversion (0,2 mL).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__012`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__013`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : VA = V/500.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__014`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,0 mL.
    → à la place, l'élève commet cette erreur : Erreur de conversion (0,2 mL).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__015`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de la matière : VA = V/500.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__016`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q10__017`
Question Q10 (0,5 pt) : Calculer le volume de solution commerciale à prélever pour préparer 1,0 L de solution S (dilution par 500).
Corrigé (pour toi seulement) : VA = 1,0 L/500 = 2,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation de la matière : VA = V/500.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,0 mL.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__002`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 1 L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge, homogénéiser.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__003`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prélève à l'éprouvette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 1 L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge, homogénéiser.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__004`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 1 L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge, homogénéiser.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__005`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 1 L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge, homogénéiser.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__006`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 1 L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge, homogénéiser.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__007`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prélève à l'éprouvette.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 1 L.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge, homogénéiser.
    → à la place, l'élève commet cette erreur : Verse l'eau sur l'acide concentré sans précaution, sans compléter au trait de jauge.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__008`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prélève à l'éprouvette.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 1 L.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge, homogénéiser.
    → à la place, l'élève commet cette erreur : Verse l'eau sur l'acide concentré sans précaution, sans compléter au trait de jauge.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__009`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 2,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 1 L.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge, homogénéiser.
    → à la place, l'élève commet cette erreur : Verse l'eau sur l'acide concentré sans précaution, sans compléter au trait de jauge.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__010`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 1 L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge, homogénéiser.
    → à la place, l'élève commet cette erreur : Verse l'eau sur l'acide concentré sans précaution, sans compléter au trait de jauge.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__011`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 2,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 1 L.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge, homogénéiser.
    → à la place, l'élève commet cette erreur : Verse l'eau sur l'acide concentré sans précaution, sans compléter au trait de jauge.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__012`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prélève à l'éprouvette.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 1 L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge, homogénéiser.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__013`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prélève à l'éprouvette.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 1 L.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge, homogénéiser.
    → à la place, l'élève commet cette erreur : Verse l'eau sur l'acide concentré sans précaution, sans compléter au trait de jauge.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__014`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 1 L.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge, homogénéiser.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__015`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prélève à l'éprouvette.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 1 L.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge, homogénéiser.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__016`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 2,0 mL.
    → à la place, l'élève commet cette erreur : Prélève à l'éprouvette.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fiole jaugée de 1 L.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Étapes : compléter au trait de jauge, homogénéiser.
    → à la place, l'élève commet cette erreur : Verse l'eau sur l'acide concentré sans précaution, sans compléter au trait de jauge.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q11__017`
Question Q11 (0,75 pt) : Proposer un protocole pour préparer 1 L de solution S, en précisant la verrerie.
Corrigé (pour toi seulement) : Prélever 2,0 mL d'acide commercial à la pipette jaugée (sous hotte, avec des gants), les verser dans une fiole jaugée de 1,000 L contenant un peu d'eau, compléter au trait de jauge, boucher et homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 2,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fiole jaugée de 1 L.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Étapes : compléter au trait de jauge, homogénéiser.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__002`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq = 14,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__003`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__004`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Véq = 14,0 mL.
    → à la place, l'élève commet cette erreur : Lit Véq au pH = 7 de façon imprécise.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 500.
    → à la place, l'élève commet cette erreur : Oublie la dilution.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA ≈ 7,0 mol/L : conforme à Q8.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `ne-jamais-melanger-eau-de-javel-et-acide__Q12__005`
Question Q12 (1 pt) : Vérifier que la concentration de l'acide commercial correspond à celle estimée en Q8. (Résolution de problème.)
Corrigé (pour toi seulement) : Véq = 14,0 mL (maximum de la dérivée). Cb·Véq = CS·VS ⇒ CS = 2,0×10^−2×14,0/20,0 = 1,4×10^−2 mol/L ; CA = 500·CS = 7,0 mol/L : conforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Véq = 14,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence (1:1).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 500.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA ≈ 7,0 mol/L : conforme à Q8.
