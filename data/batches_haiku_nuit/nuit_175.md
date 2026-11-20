# Lot 175 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_175.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Utilisation médicale du technétium
Contexte et données : Le technétium 99 (Tc, Z = 43) est obtenu par désintégration β− du molybdène 99 (Mo, Z = 42). Diagramme (N,Z) : isotopes stables du molybdène Mo95, Mo96, Mo97, Mo98 (et d'autres). Demi-vies : Mo99 66 h (β−) ; Tc99* 6 h (émission γ). h = 6,63×10^−34 J·s ; 1 eV = 1,60×10^−19 J ; E = h·ν ; rayons γ pour ν > 3×10^19 Hz. ETc = 141 keV ; A0 ≈ 700 MBq ; dN/dt + λN = 0 ; A = λ·N. Précautions tant que l'activité dépasse 3 % de A0. Thallium 201 : demi-vie 3,04 jours, γ de 167 keV, 0,8267 €/MBq, 1 injection ; technétium 99 : 6 h, 141 keV, 0,0378 €/MBq, 2 injections.

### Fiche `utilisation-medicale-du-technetium__Q2__016`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.

### Fiche `utilisation-medicale-du-technetium__Q2__017`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux isotopes stables du molybdène correctement cités.
    → à la place, l'élève commet cette erreur : Cite un isotope instable.

### Fiche `utilisation-medicale-du-technetium__Q3__002`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q3__003`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q3__004`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée.
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électron.
    → à la place, l'élève commet cette erreur : Répond « photon ».

### Fiche `utilisation-medicale-du-technetium__Q3__005`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q3__006`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée.
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électron.
    → à la place, l'élève commet cette erreur : Répond « photon ».

### Fiche `utilisation-medicale-du-technetium__Q3__007`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée.
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q3__008`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q3__009`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q3__010`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électron.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `utilisation-medicale-du-technetium__Q3__011`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée.
    → à la place, l'élève commet cette erreur : Écrit e(0,+1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électron.
    → à la place, l'élève commet cette erreur : Répond « photon ».

### Fiche `utilisation-medicale-du-technetium__Q3__012`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q3__013`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q3__014`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q3__015`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électron.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `utilisation-medicale-du-technetium__Q3__016`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Électron.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `utilisation-medicale-du-technetium__Q3__017`
Question Q3 (0,5 pt) : Écrire l'équation de la désintégration de Mo99 en Tc99 et nommer la particule émise.
Corrigé (pour toi seulement) : Mo(99,42) → Tc(99,43) + e(0,−1) ; électron.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électron.

### Fiche `utilisation-medicale-du-technetium__Q4__002`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Argument : demi-vie de Mo99 ≈ 3 jours.
    → à la place, l'élève commet cette erreur : Raisonne avec la demi-vie de Tc (6 h) seulement.

### Fiche `utilisation-medicale-du-technetium__Q4__003`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q4__004`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Argument : demi-vie de Mo99 ≈ 3 jours.
    → à la place, l'élève commet cette erreur : Raisonne avec la demi-vie de Tc (6 h) seulement.

### Fiche `utilisation-medicale-du-technetium__Q4__005`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q4__006`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q4__007`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Argument : demi-vie de Mo99 ≈ 3 jours.
    → à la place, l'élève commet cette erreur : Raisonne avec la demi-vie de Tc (6 h) seulement.

### Fiche `utilisation-medicale-du-technetium__Q4__008`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie ».
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q4__009`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q4__010`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q4__011`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Argument : demi-vie de Mo99 ≈ 3 jours.
    → à la place, l'élève commet cette erreur : Raisonne avec la demi-vie de Tc (6 h) seulement.

### Fiche `utilisation-medicale-du-technetium__Q4__012`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Argument : demi-vie de Mo99 ≈ 3 jours.
    → à la place, l'élève commet cette erreur : Raisonne avec la demi-vie de Tc (6 h) seulement.

### Fiche `utilisation-medicale-du-technetium__Q4__013`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Argument : demi-vie de Mo99 ≈ 3 jours.
    → à la place, l'élève commet cette erreur : Raisonne avec la demi-vie de Tc (6 h) seulement.

### Fiche `utilisation-medicale-du-technetium__Q4__014`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q4__015`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q4__016`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition du temps de demi-vie.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Argument : demi-vie de Mo99 ≈ 3 jours.
    → à la place, l'élève commet cette erreur : Raisonne avec la demi-vie de Tc (6 h) seulement.

### Fiche `utilisation-medicale-du-technetium__Q4__017`
Question Q4 (0,5 pt) : Rappeler la définition du temps de demi-vie et justifier que les services ne disposent d'une source de Tc99 que pour quelques jours.
Corrigé (pour toi seulement) : Durée pour que la moitié des noyaux initiaux se désintègrent. Le molybdène, source du technétium, a une demi-vie de 66 h (≈ 3 jours) : au bout de quelques jours, il reste peu de molybdène pour produire du technétium.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition du temps de demi-vie.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Argument : demi-vie de Mo99 ≈ 3 jours.

### Fiche `utilisation-medicale-du-technetium__Q5__002`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν = E/h avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__003`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine γ, compatible.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `utilisation-medicale-du-technetium__Q5__004`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν = E/h avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν ≈ 3,4×10^19 Hz.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine γ, compatible.
    → à la place, l'élève commet cette erreur : Annonce le domaine X sans comparer.

### Fiche `utilisation-medicale-du-technetium__Q5__005`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__006`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν ≈ 3,4×10^19 Hz.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__007`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__008`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν ≈ 3,4×10^19 Hz.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__009`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν = E/h avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^3 du keV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν ≈ 3,4×10^19 Hz.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine γ, compatible.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `utilisation-medicale-du-technetium__Q5__010`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__011`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν = E/h avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν ≈ 3,4×10^19 Hz.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine γ, compatible.
    → à la place, l'élève commet cette erreur : Annonce le domaine X sans comparer.

### Fiche `utilisation-medicale-du-technetium__Q5__012`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine γ, compatible.
    → à la place, l'élève commet cette erreur : Annonce le domaine X sans comparer.

### Fiche `utilisation-medicale-du-technetium__Q5__013`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__014`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν = E/h avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^3 du keV.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν ≈ 3,4×10^19 Hz.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__015`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν ≈ 3,4×10^19 Hz.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.

### Fiche `utilisation-medicale-du-technetium__Q5__016`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ν = E/h avec conversion keV → J.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10^3 du keV.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine γ, compatible.
    → à la place, l'élève commet cette erreur : Annonce le domaine X sans comparer.

### Fiche `utilisation-medicale-du-technetium__Q5__017`
Question Q5 (0,75 pt) : Vérifier que l'énergie des photons (141 keV) est compatible avec l'utilisation d'une gamma-caméra.
Corrigé (pour toi seulement) : ν = E/h = 141×10^3×1,60×10^−19/6,63×10^−34 ≈ 3,40×10^19 Hz > 3×10^19 Hz : rayons γ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν = E/h avec conversion keV → J.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ν ≈ 3,4×10^19 Hz.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine γ, compatible.
