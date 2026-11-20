# Lot 135 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_135.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Performances des bolomètres de Planck
Contexte et données : Fond diffus cosmologique (CMB) de température TCMB = 2,725 K ; bolomètre sensible à f0 = 217 GHz ; c = 3,00×10^8 m/s. Domaines : infrarouge de 0,8 µm à 1 mm (le tableau écrit « 0,8 à 1 mm ») ; micro-ondes de 1 à 300 mm ; radio de 0,1 à 1 km. P = σ·T^4·S, σ = 5,67×10^−8 W·m^−2·K^−4 ; SCMB = 9,93×10^−8 m² ; un filtre sélectionne 25,2 % de la puissance. Psyst = −(T − T0)/Rth, puissance reçue par un système à la température T en contact avec un thermostat à T0. Partie sensible à la température T, thermostat plus froid à TT. Équation : dT/dt + T/(Rcontact·Cbolo) = PCMB/Cbolo + TT/(Rcontact·Cbolo). TT = 0,100 K ; Rcontact = 3,75×10^9 K/W ; Cbolo = 0,40×10^−12 J/K ; 1 W = 1 J/s. Solution : T(t) = TT + T1·(1 − e^(−t/τ)). Mesure fiable après 5τ ; chaque zone du ciel est balayée pendant 14 ms.

### Fiche `performances-des-bolometres-de-planck__Q2__016`
Question Q2 (0,5 pt) : Montrer que la puissance reçue à travers le filtre vaut PCMB = 7,82×10^−14 W.
Corrigé (pour toi seulement) : PCMB = 0,252×σ·T^4·S = 0,252×5,67×10^−8×2,725^4×9,93×10^−8 ≈ 7,82×10^−14 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCMB = 0,252·σ·T^4·S.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,82×10^−14 W.

### Fiche `performances-des-bolometres-de-planck__Q2__017`
Question Q2 (0,5 pt) : Montrer que la puissance reçue à travers le filtre vaut PCMB = 7,82×10^−14 W.
Corrigé (pour toi seulement) : PCMB = 0,252×σ·T^4·S = 0,252×5,67×10^−8×2,725^4×9,93×10^−8 ≈ 7,82×10^−14 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCMB = 0,252·σ·T^4·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 7,82×10^−14 W.

### Fiche `performances-des-bolometres-de-planck__Q3__002`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Interprète PT < 0 comme une énergie reçue.

### Fiche `performances-des-bolometres-de-planck__Q3__003`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT = −(T − TT)/Rcontact.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `performances-des-bolometres-de-planck__Q3__004`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT = −(T − TT)/Rcontact.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Interprète PT < 0 comme une énergie reçue.

### Fiche `performances-des-bolometres-de-planck__Q3__005`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T > TT (thermostat plus froid).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `performances-des-bolometres-de-planck__Q3__006`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT = −(T − TT)/Rcontact.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Interprète PT < 0 comme une énergie reçue.

### Fiche `performances-des-bolometres-de-planck__Q3__007`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT = −(T − TT)/Rcontact.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `performances-des-bolometres-de-planck__Q3__008`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T > TT (thermostat plus froid).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT < 0 : énergie cédée par la partie sensible.

### Fiche `performances-des-bolometres-de-planck__Q3__009`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT = −(T − TT)/Rcontact.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T > TT (thermostat plus froid).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `performances-des-bolometres-de-planck__Q3__010`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT < 0 : énergie cédée par la partie sensible.

### Fiche `performances-des-bolometres-de-planck__Q3__011`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `performances-des-bolometres-de-planck__Q3__012`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT = −(T − TT)/Rcontact.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT < 0 : énergie cédée par la partie sensible.

### Fiche `performances-des-bolometres-de-planck__Q3__013`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T > TT (thermostat plus froid).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Interprète PT < 0 comme une énergie reçue.

### Fiche `performances-des-bolometres-de-planck__Q3__014`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T > TT (thermostat plus froid).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT < 0 : énergie cédée par la partie sensible.

### Fiche `performances-des-bolometres-de-planck__Q3__015`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T > TT (thermostat plus froid).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Interprète PT < 0 comme une énergie reçue.

### Fiche `performances-des-bolometres-de-planck__Q3__016`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT < 0 : énergie cédée par la partie sensible.

### Fiche `performances-des-bolometres-de-planck__Q3__017`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT = −(T − TT)/Rcontact.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T > TT (thermostat plus froid).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT < 0 : énergie cédée par la partie sensible.

### Fiche `performances-des-bolometres-de-planck__Q4__002`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme des puissances reçues × Δt.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__003`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme des puissances reçues × Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__004`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme des puissances reçues × Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.
    → à la place, l'élève commet cette erreur : Oublie Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__005`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme des puissances reçues × Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.
    → à la place, l'élève commet cette erreur : Signe + devant (T − TT)/Rcontact.

### Fiche `performances-des-bolometres-de-planck__Q4__006`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme des puissances reçues × Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `performances-des-bolometres-de-planck__Q4__007`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme des puissances reçues × Δt.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `performances-des-bolometres-de-planck__Q4__008`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme des puissances reçues × Δt.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__009`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme des puissances reçues × Δt.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.
    → à la place, l'élève commet cette erreur : Oublie Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__010`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme des puissances reçues × Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.
    → à la place, l'élève commet cette erreur : Oublie Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__011`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme des puissances reçues × Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__012`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme des puissances reçues × Δt.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `performances-des-bolometres-de-planck__Q4__013`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme des puissances reçues × Δt.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.
    → à la place, l'élève commet cette erreur : Signe + devant (T − TT)/Rcontact.

### Fiche `performances-des-bolometres-de-planck__Q4__014`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme des puissances reçues × Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__015`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme des puissances reçues × Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__016`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme des puissances reçues × Δt.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.
    → à la place, l'élève commet cette erreur : Oublie Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__017`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Somme des puissances reçues × Δt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.

### Fiche `performances-des-bolometres-de-planck__Q5__002`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.
    → à la place, l'élève commet cette erreur : Unité en watts.

### Fiche `performances-des-bolometres-de-planck__Q5__003`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q5__004`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = W + Q avec les grandeurs nommées.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.
    → à la place, l'élève commet cette erreur : Unité en watts.

### Fiche `performances-des-bolometres-de-planck__Q5__005`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.
    → à la place, l'élève commet cette erreur : Unité en watts.

### Fiche `performances-des-bolometres-de-planck__Q5__006`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.
    → à la place, l'élève commet cette erreur : Unité en watts.

### Fiche `performances-des-bolometres-de-planck__Q5__007`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = W + Q avec les grandeurs nommées.
    → à la place, l'élève commet cette erreur : Écrit ΔU = W − Q sans convention.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `performances-des-bolometres-de-planck__Q5__008`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q5__009`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q5__010`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = W + Q avec les grandeurs nommées.
    → à la place, l'élève commet cette erreur : Écrit ΔU = W − Q sans convention.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q5__011`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `performances-des-bolometres-de-planck__Q5__012`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q5__013`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q5__014`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q5__015`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q5__016`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = W + Q avec les grandeurs nommées.
    → à la place, l'élève commet cette erreur : Écrit ΔU = W − Q sans convention.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.
    → à la place, l'élève commet cette erreur : Unité en watts.

### Fiche `performances-des-bolometres-de-planck__Q5__017`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = W + Q avec les grandeurs nommées.
    → à la place, l'élève commet cette erreur : Écrit ΔU = W − Q sans convention.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.
    → à la place, l'élève commet cette erreur : Unité en watts.
