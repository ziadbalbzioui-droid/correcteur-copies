# Lot 178 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_178.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Viscosimètre à chute de bille
Contexte et données : Bille d'acier en chute verticale dans l'huile C ; axe Oz vertical vers le bas, vecteur unitaire k. Données : ρh = 8,31×10^2 kg/m³ ; ρb = 1,06×10^3 kg/m³ ; r = 0,993 mm ; g = 9,81 m/s² ; Vb = (4/3)π·r³ ; compatibilité : |x − xref|/u(x). Forces : poids P ; poussée d'Archimède PA = −ρh·Vb·g·k ; frottement f = −α·ηC·v·k, avec α = 1,92×10^−2 m. vlim = 5,37 mm/s ; ηréf = 0,093 N·m^−2·s ; u(ηC) = 0,003 N·m^−2·s. Solution : v(t) = vlim·(1 − e^(−t/τ)), τ = 4ρb·π·r³/(3α·ηC). Hauteur du tube ≈ 15 cm.

### Fiche `viscosimetre-a-chute-de-bille__Q4__006`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : P = PA + f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__007`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : P = PA + f.
    → à la place, l'élève commet cette erreur : Signe de la poussée d'Archimède faux (ρb + ρh).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = ρb·Vb et expression finale.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `viscosimetre-a-chute-de-bille__Q4__008`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : P = PA + f.
    → à la place, l'élève commet cette erreur : Signe de la poussée d'Archimède faux (ρb + ρh).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__009`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : somme des forces nulle.
    → à la place, l'élève commet cette erreur : Utilise m·a ≠ 0 en régime permanent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : P = PA + f.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__010`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : somme des forces nulle.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : P = PA + f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__011`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : somme des forces nulle.
    → à la place, l'élève commet cette erreur : Utilise m·a ≠ 0 en régime permanent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : P = PA + f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = ρb·Vb et expression finale.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `viscosimetre-a-chute-de-bille__Q4__012`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : P = PA + f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__013`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : P = PA + f.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = ρb·Vb et expression finale.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `viscosimetre-a-chute-de-bille__Q4__014`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : P = PA + f.
    → à la place, l'élève commet cette erreur : Signe de la poussée d'Archimède faux (ρb + ρh).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = ρb·Vb et expression finale.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__015`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : P = PA + f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__016`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : somme des forces nulle.
    → à la place, l'élève commet cette erreur : Utilise m·a ≠ 0 en régime permanent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : P = PA + f.
    → à la place, l'élève commet cette erreur : Signe de la poussée d'Archimède faux (ρb + ρh).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__017`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : P = PA + f.
    → à la place, l'élève commet cette erreur : Signe de la poussée d'Archimède faux (ρb + ρh).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q5__002`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (mm → m) et unité.

### Fiche `viscosimetre-a-chute-de-bille__Q5__003`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC ≈ 0,089 N·m^−2·s.
    → à la place, l'élève commet cette erreur : Utilise r² au lieu de r³.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (mm → m) et unité.
    → à la place, l'élève commet cette erreur : Oublie de convertir r et vlim en m.

### Fiche `viscosimetre-a-chute-de-bille__Q5__004`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (mm → m) et unité.
    → à la place, l'élève commet cette erreur : Oublie de convertir r et vlim en m.

### Fiche `viscosimetre-a-chute-de-bille__Q5__005`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (mm → m) et unité.

### Fiche `viscosimetre-a-chute-de-bille__Q5__006`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC ≈ 0,089 N·m^−2·s.
    → à la place, l'élève commet cette erreur : Utilise r² au lieu de r³.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (mm → m) et unité.
    → à la place, l'élève commet cette erreur : Oublie de convertir r et vlim en m.

### Fiche `viscosimetre-a-chute-de-bille__Q5__007`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (mm → m) et unité.

### Fiche `viscosimetre-a-chute-de-bille__Q5__008`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (mm → m) et unité.
    → à la place, l'élève commet cette erreur : Oublie de convertir r et vlim en m.

### Fiche `viscosimetre-a-chute-de-bille__Q5__009`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC ≈ 0,089 N·m^−2·s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (mm → m) et unité.

### Fiche `viscosimetre-a-chute-de-bille__Q5__010`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC ≈ 0,089 N·m^−2·s.
    → à la place, l'élève commet cette erreur : Utilise r² au lieu de r³.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (mm → m) et unité.
    → à la place, l'élève commet cette erreur : Oublie de convertir r et vlim en m.

### Fiche `viscosimetre-a-chute-de-bille__Q5__011`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (mm → m) et unité.
    → à la place, l'élève commet cette erreur : Oublie de convertir r et vlim en m.

### Fiche `viscosimetre-a-chute-de-bille__Q5__012`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (mm → m) et unité.

### Fiche `viscosimetre-a-chute-de-bille__Q5__013`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (mm → m) et unité.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `viscosimetre-a-chute-de-bille__Q5__014`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (mm → m) et unité.

### Fiche `viscosimetre-a-chute-de-bille__Q5__015`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC ≈ 0,089 N·m^−2·s.
    → à la place, l'élève commet cette erreur : Utilise r² au lieu de r³.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (mm → m) et unité.
    → à la place, l'élève commet cette erreur : Oublie de convertir r et vlim en m.

### Fiche `viscosimetre-a-chute-de-bille__Q5__016`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (mm → m) et unité.

### Fiche `viscosimetre-a-chute-de-bille__Q5__017`
Question Q5 (0,5 pt) : Calculer ηC (vlim = 5,37 mm/s).
Corrigé (pour toi seulement) : ηC = (4/3)π·(0,993×10^−3)³×9,81×(1 060 − 831)/(1,92×10^−2×5,37×10^−3) ≈ 8,9×10^−2 N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC ≈ 0,089 N·m^−2·s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (mm → m) et unité.
    → à la place, l'élève commet cette erreur : Oublie de convertir r et vlim en m.

### Fiche `viscosimetre-a-chute-de-bille__Q6__002`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `viscosimetre-a-chute-de-bille__Q6__003`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__004`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__005`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Compare z à 1 et conclut au désaccord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__006`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__007`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1,3.
    → à la place, l'élève commet cette erreur : Oublie la valeur absolue.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Compare z à 1 et conclut au désaccord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__008`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1,3.
    → à la place, l'élève commet cette erreur : Oublie la valeur absolue.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__009`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__010`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z < 2 : accord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__011`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `viscosimetre-a-chute-de-bille__Q6__012`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1,3.
    → à la place, l'élève commet cette erreur : Oublie la valeur absolue.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Compare z à 1 et conclut au désaccord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__013`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `viscosimetre-a-chute-de-bille__Q6__014`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Compare z à 1 et conclut au désaccord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__015`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Compare z à 1 et conclut au désaccord.

### Fiche `viscosimetre-a-chute-de-bille__Q6__016`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `viscosimetre-a-chute-de-bille__Q6__017`
Question Q6 (0,5 pt) : Déterminer si ηC est en accord avec la valeur de référence (ηréf = 0,093, u = 0,003).
Corrigé (pour toi seulement) : z = |0,089 − 0,093|/0,003 ≈ 1,3 < 2 : en accord.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 1,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `viscosimetre-a-chute-de-bille__Q7__002`
Question Q7 (0,75 pt) : Avec la deuxième loi de Newton, montrer que a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Corrigé (pour toi seulement) : Système {bille}, référentiel galiléen : P + PA + f = m·a. Projection sur Oz : m·g − ρh·Vb·g − α·ηC·v = m·a ⇒ a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection avec les bons signes.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise sous la forme demandée.
    → à la place, l'élève commet cette erreur : Oublie de diviser tous les termes par m.

### Fiche `viscosimetre-a-chute-de-bille__Q7__003`
Question Q7 (0,75 pt) : Avec la deuxième loi de Newton, montrer que a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Corrigé (pour toi seulement) : Système {bille}, référentiel galiléen : P + PA + f = m·a. Projection sur Oz : m·g − ρh·Vb·g − α·ηC·v = m·a ⇒ a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection avec les bons signes.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.

### Fiche `viscosimetre-a-chute-de-bille__Q7__004`
Question Q7 (0,75 pt) : Avec la deuxième loi de Newton, montrer que a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Corrigé (pour toi seulement) : Système {bille}, référentiel galiléen : P + PA + f = m·a. Projection sur Oz : m·g − ρh·Vb·g − α·ηC·v = m·a ⇒ a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection avec les bons signes.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.

### Fiche `viscosimetre-a-chute-de-bille__Q7__005`
Question Q7 (0,75 pt) : Avec la deuxième loi de Newton, montrer que a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Corrigé (pour toi seulement) : Système {bille}, référentiel galiléen : P + PA + f = m·a. Projection sur Oz : m·g − ρh·Vb·g − α·ηC·v = m·a ⇒ a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection avec les bons signes.
    → à la place, l'élève commet cette erreur : Frottement compté positivement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise sous la forme demandée.
    → à la place, l'élève commet cette erreur : Oublie de diviser tous les termes par m.

### Fiche `viscosimetre-a-chute-de-bille__Q7__006`
Question Q7 (0,75 pt) : Avec la deuxième loi de Newton, montrer que a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Corrigé (pour toi seulement) : Système {bille}, référentiel galiléen : P + PA + f = m·a. Projection sur Oz : m·g − ρh·Vb·g − α·ηC·v = m·a ⇒ a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection avec les bons signes.
    → à la place, l'élève commet cette erreur : Frottement compté positivement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.

### Fiche `viscosimetre-a-chute-de-bille__Q7__007`
Question Q7 (0,75 pt) : Avec la deuxième loi de Newton, montrer que a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Corrigé (pour toi seulement) : Système {bille}, référentiel galiléen : P + PA + f = m·a. Projection sur Oz : m·g − ρh·Vb·g − α·ηC·v = m·a ⇒ a = (1 − ρh·Vb/m)·g − (α·ηC/m)·v.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection avec les bons signes.
    → à la place, l'élève commet cette erreur : Frottement compté positivement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise sous la forme demandée.
