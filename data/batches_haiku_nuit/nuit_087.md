# Lot 087 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_087.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La yaourtière
Contexte et données : Système {S} : yaourtière avec 7 pots (700 mL de lait, 2 g de ferments). Chauffage de 8 h : étape A (de 20 °C à 43 °C, durée ΔtA) puis étape B (maintien à 43 °C). Données : 1 kWh = 3 600 kJ ; PA = 150 W ; PB = 20 W ; C = 4,0×10^3 J/K ; θfab = 43 °C ; θamb = 20 °C ; 85 % de l'énergie électrique est transférée au système pendant A. Coûts : 1 kWh = 0,20 € ; 1 L de lait = 1,05 € ; 2 g de ferments = 0,64 € ; 1 yaourt du commerce = 0,35 €. Partie 2 : pot {P} placé au réfrigérateur. Φ = h·S·(θ − θréfri) avec h = 10 W·m^−2·K^−1, S = 0,019 m² ; m = 0,19 kg ; θréfri = 4,0 °C ; θ0 = 30 °C ; cY = 2,5×10^3 J·kg^−1·K^−1. Modèle : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec τ = m·cY/(h·S).

### Fiche `la-yaourtiere__Q1__016`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.
    → à la place, l'élève commet cette erreur : Convertit seulement une des températures en kelvins (Δθ faux).

### Fiche `la-yaourtiere__Q1__017`
Question Q1 (0,5 pt) : Montrer que l'énergie thermique Qchauffage transférée à {S} lors de l'étape A est voisine de 9,2×10^4 J.
Corrigé (pour toi seulement) : Premier principe, sans travail : ΔU = Q = C·(θfab − θamb) = 4,0×10^3×(43 − 20) = 9,2×10^4 J.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q (W = 0) et ΔU = C·Δθ.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = 4,0×10^3×23 = 9,2×10^4 J.
    → à la place, l'élève commet cette erreur : Convertit seulement une des températures en kelvins (Δθ faux).

### Fiche `la-yaourtiere__Q2__002`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__003`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
    → à la place, l'élève commet cette erreur : Divise par PA sans le facteur 0,85, ou multiplie par 0,85.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.
    → à la place, l'élève commet cette erreur : Erreur de conversion secondes → minutes.

### Fiche `la-yaourtiere__Q2__004`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__005`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__006`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__007`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__008`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__009`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
    → à la place, l'élève commet cette erreur : Divise par PA sans le facteur 0,85, ou multiplie par 0,85.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__010`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-yaourtiere__Q2__011`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__012`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.
    → à la place, l'élève commet cette erreur : Erreur de conversion secondes → minutes.

### Fiche `la-yaourtiere__Q2__013`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-yaourtiere__Q2__014`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__015`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
    → à la place, l'élève commet cette erreur : Divise par PA sans le facteur 0,85, ou multiplie par 0,85.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.
    → à la place, l'élève commet cette erreur : Erreur de conversion secondes → minutes.

### Fiche `la-yaourtiere__Q2__016`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA = Q/(0,85·PA).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q2__017`
Question Q2 (0,75 pt) : Calculer ΔtA (85 % de l'énergie électrique transférée). En déduire que ΔtB est de l'ordre de 7 h 50 min.
Corrigé (pour toi seulement) : 0,85·PA·ΔtA = Qchauffage ⇒ ΔtA = 9,2×10^4/(0,85×150) ≈ 7,2×10^2 s ≈ 12 min. ΔtB = 8 h − 12 min = 7 h 48 min ≈ 7 h 50 min.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔtA = Q/(0,85·PA).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtA ≈ 7,2×10^2 s ≈ 12 min.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔtB = 8 h − ΔtA ≈ 7 h 48 min.

### Fiche `la-yaourtiere__Q3__002`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,35 € : argument vérifié.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `la-yaourtiere__Q3__003`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût par yaourt ≈ 0,20 € (division par 7).
    → à la place, l'élève commet cette erreur : Oublie de diviser par 7.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,35 € : argument vérifié.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `la-yaourtiere__Q3__004`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,35 € : argument vérifié.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-yaourtiere__Q3__005`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,35 € : argument vérifié.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-yaourtiere__Q3__006`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,35 € : argument vérifié.

### Fiche `la-yaourtiere__Q3__007`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,35 € : argument vérifié.

### Fiche `la-yaourtiere__Q3__008`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,35 € : argument vérifié.

### Fiche `la-yaourtiere__Q3__009`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
    → à la place, l'élève commet cette erreur : Oublie la conversion J → kWh (coût électrique énorme).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,35 € : argument vérifié.

### Fiche `la-yaourtiere__Q3__010`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
    → à la place, l'élève commet cette erreur : Néglige l'étape B ou l'étape A.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,35 € : argument vérifié.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `la-yaourtiere__Q3__011`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,35 € : argument vérifié.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `la-yaourtiere__Q3__012`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,35 € : argument vérifié.

### Fiche `la-yaourtiere__Q3__013`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
    → à la place, l'élève commet cette erreur : Oublie la conversion J → kWh (coût électrique énorme).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,35 € : argument vérifié.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-yaourtiere__Q3__014`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,35 € : argument vérifié.

### Fiche `la-yaourtiere__Q3__015`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,35 € : argument vérifié.

### Fiche `la-yaourtiere__Q3__016`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Coût par yaourt ≈ 0,20 € (division par 7).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 0,35 € : argument vérifié.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-yaourtiere__Q3__017`
Question Q3 (1 pt) : Estimer le prix de fabrication d'un yaourt maison. Discuter l'argument du coût.
Corrigé (pour toi seulement) : Lait : 0,700×1,05 ≈ 0,74 € ; ferments : 0,64 € ; électricité : EA = 150×722 ≈ 1,1×10^5 J ≈ 0,030 kWh, EB = 20×28 080 ≈ 5,6×10^5 J ≈ 0,156 kWh, total ≈ 0,19 kWh ≈ 0,04 €. Total ≈ 1,42 € pour 7 yaourts, soit ≈ 0,20 € par yaourt < 0,35 € : économie d'environ 43 %, l'argument est vérifié.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût des ingrédients (lait 0,74 € + ferments 0,64 €).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique (étapes A et B) ≈ 0,19 kWh convertie en kWh.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Coût par yaourt ≈ 0,20 € (division par 7).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 0,35 € : argument vérifié.

### Fiche `la-yaourtiere__Q4__002`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement (les trois).
    → à la place, l'élève commet cette erreur : Cite « évaporation » à la place du rayonnement.

### Fiche `la-yaourtiere__Q4__003`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__004`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__005`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__006`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__007`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__008`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__009`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__010`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__011`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__012`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__013`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__014`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement (les trois).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `la-yaourtiere__Q4__015`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement (les trois).

### Fiche `la-yaourtiere__Q4__016`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement (les trois).
    → à la place, l'élève commet cette erreur : N'en cite que deux.

### Fiche `la-yaourtiere__Q4__017`
Question Q4 (0,5 pt) : Nommer les trois modes de transfert thermique permettant le refroidissement de {P}.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement (les trois).
    → à la place, l'élève commet cette erreur : Cite « évaporation » à la place du rayonnement.
