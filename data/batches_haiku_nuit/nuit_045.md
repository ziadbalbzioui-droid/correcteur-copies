# Lot 045 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_045.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Étude d'une lessive multi-usages
Contexte et données : Lessive au carbonate de sodium (annoncé entre 30 et 60 % en masse). M(Na2CO3) = 106,0 g/mol ; pKA1(CO2,aq/HCO3−) = 6,4 ; pKA2(HCO3−/CO3^2−) = 10,3. Figure 1 (diagramme de distribution) : courbe 1 majoritaire à pH faible, courbe 2 au milieu, courbe 3 à pH élevé ; les courbes 2 et 3 se croisent à 50 % pour pH = 10,3. Protocole : 4,0 g de lessive dissous dans une fiole de 100,0 mL, solution diluée 10 fois, 50,0 mL titrés par HCl à cA = 1,0×10^−1 mol/L. Figure 2 : première équivalence à Véq1 = 7,5 mL (extremum de la dérivée), seconde à Véq2 = 16,9 mL. Pour du carbonate de sodium pur, Véq2 = 2·Véq1.

### Fiche `etude-d-une-lessive-multi-usages__Q3__012`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 2 et 3 à pH = 10,3.

### Fiche `etude-d-une-lessive-multi-usages__Q3__013`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 1 et 2.

### Fiche `etude-d-une-lessive-multi-usages__Q3__014`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 2 et 3 à pH = 10,3.

### Fiche `etude-d-une-lessive-multi-usages__Q3__015`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 2 et 3 à pH = 10,3.

### Fiche `etude-d-une-lessive-multi-usages__Q3__016`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.
    → à la place, l'élève commet cette erreur : Utilise l'intersection des courbes 1 et 2.

### Fiche `etude-d-une-lessive-multi-usages__Q3__017`
Question Q3 (0,5 pt) : Expliquer comment retrouver pKA2 sur la figure 1.
Corrigé (pour toi seulement) : pH = pKA2 + log([CO3^2−]/[HCO3−]) ; quand les deux espèces sont à 50 %, pH = pKA2 : intersection des courbes 2 et 3 à pH = 10,3.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation pH = pKA + log(base/acide) ou égalité des concentrations.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Intersection des courbes 2 et 3 à pH = 10,3.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `etude-d-une-lessive-multi-usages__Q4__002`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton / formation de HO−.

### Fiche `etude-d-une-lessive-multi-usages__Q4__003`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton / formation de HO−.
    → à la place, l'élève commet cette erreur : Dit que l'ion carbonate cède un proton.

### Fiche `etude-d-une-lessive-multi-usages__Q4__004`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton / formation de HO−.
    → à la place, l'élève commet cette erreur : Dit que l'ion carbonate cède un proton.

### Fiche `etude-d-une-lessive-multi-usages__Q4__005`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton / formation de HO−.

### Fiche `etude-d-une-lessive-multi-usages__Q4__006`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton / formation de HO−.

### Fiche `etude-d-une-lessive-multi-usages__Q4__007`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton / formation de HO−.

### Fiche `etude-d-une-lessive-multi-usages__Q4__008`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton / formation de HO−.

### Fiche `etude-d-une-lessive-multi-usages__Q4__009`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Produit H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton / formation de HO−.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `etude-d-une-lessive-multi-usages__Q4__010`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Produit H3O+.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton / formation de HO−.

### Fiche `etude-d-une-lessive-multi-usages__Q4__011`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton / formation de HO−.
    → à la place, l'élève commet cette erreur : Dit que l'ion carbonate cède un proton.

### Fiche `etude-d-une-lessive-multi-usages__Q4__012`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton / formation de HO−.

### Fiche `etude-d-une-lessive-multi-usages__Q4__013`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton / formation de HO−.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `etude-d-une-lessive-multi-usages__Q4__014`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Produit H3O+.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton / formation de HO−.
    → à la place, l'élève commet cette erreur : Dit que l'ion carbonate cède un proton.

### Fiche `etude-d-une-lessive-multi-usages__Q4__015`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton / formation de HO−.
    → à la place, l'élève commet cette erreur : Dit que l'ion carbonate cède un proton.

### Fiche `etude-d-une-lessive-multi-usages__Q4__016`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H2O ⇄ HCO3− + HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Capte un proton / formation de HO−.

### Fiche `etude-d-une-lessive-multi-usages__Q4__017`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction entre CO3^2− et l'eau ; justifier le caractère basique.
Corrigé (pour toi seulement) : CO3^2− + H2O ⇄ HCO3− + HO− : l'ion carbonate capte un proton et libère des ions HO−, la solution est basique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H2O ⇄ HCO3− + HO−.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Capte un proton / formation de HO−.
    → à la place, l'élève commet cette erreur : Dit que l'ion carbonate cède un proton.

### Fiche `etude-d-une-lessive-multi-usages__Q6__002`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__003`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `etude-d-une-lessive-multi-usages__Q6__004`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__005`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__006`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__007`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__008`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__009`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__010`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `etude-d-une-lessive-multi-usages__Q6__011`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__012`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__013`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `etude-d-une-lessive-multi-usages__Q6__014`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__015`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__016`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.

### Fiche `etude-d-une-lessive-multi-usages__Q6__017`
Question Q6 (0,25 pt) : Préciser, en justifiant, la verrerie pour préparer 100,0 mL de solution diluée 10 fois.
Corrigé (pour toi seulement) : V0 = V1/10 = 10,0 mL : pipette jaugée de 10,0 mL et fiole jaugée de 100,0 mL.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 10,0 mL et fiole de 100,0 mL, justifiées.
    → à la place, l'élève commet cette erreur : Éprouvette graduée.

### Fiche `etude-d-une-lessive-multi-usages__Q7__002`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__003`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__004`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H3O+ → HCO3− + H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__005`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.

### Fiche `etude-d-une-lessive-multi-usages__Q7__006`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__007`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H3O+ → HCO3− + H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__008`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H3O+ → HCO3− + H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__009`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H3O+ → HCO3− + H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__010`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H3O+ → HCO3− + H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__011`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CO3^2− + H3O+ → HCO3− + H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__012`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.

### Fiche `etude-d-une-lessive-multi-usages__Q7__013`
Question Q7 (0,25 pt) : Écrire l'équation de la réaction support du titrage jusqu'à la première équivalence.
Corrigé (pour toi seulement) : CO3^2− + H3O+ → HCO3− + H2O.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CO3^2− + H3O+ → HCO3− + H2O.
    → à la place, l'élève commet cette erreur : Écrit CO3^2− + 2H3O+ → CO2 + 3H2O.
