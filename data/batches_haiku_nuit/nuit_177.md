# Lot 177 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_177.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `utilisation-medicale-du-technetium__Q9__004`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__005`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__006`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__007`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__008`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln et signe correct.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `utilisation-medicale-du-technetium__Q9__009`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__010`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__011`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln et signe correct.
    → à la place, l'élève commet cette erreur : Erreur de signe sur ln(1/2).

### Fiche `utilisation-medicale-du-technetium__Q9__012`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__013`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__014`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln et signe correct.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `utilisation-medicale-du-technetium__Q9__015`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

### Fiche `utilisation-medicale-du-technetium__Q9__016`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N(t1/2) = N0/2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln et signe correct.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `utilisation-medicale-du-technetium__Q9__017`
Question Q9 (0,5 pt) : Montrer que λ = ln2/t1/2.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ e^(−λt1/2) = 1/2 ⇒ λ·t1/2 = ln2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N(t1/2) = N0/2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln et signe correct.

---
## Exercice : Viscosimètre à chute de bille
Contexte et données : Bille d'acier en chute verticale dans l'huile C ; axe Oz vertical vers le bas, vecteur unitaire k. Données : ρh = 8,31×10^2 kg/m³ ; ρb = 1,06×10^3 kg/m³ ; r = 0,993 mm ; g = 9,81 m/s² ; Vb = (4/3)π·r³ ; compatibilité : |x − xref|/u(x). Forces : poids P ; poussée d'Archimède PA = −ρh·Vb·g·k ; frottement f = −α·ηC·v·k, avec α = 1,92×10^−2 m. vlim = 5,37 mm/s ; ηréf = 0,093 N·m^−2·s ; u(ηC) = 0,003 N·m^−2·s. Solution : v(t) = vlim·(1 − e^(−t/τ)), τ = 4ρb·π·r³/(3α·ηC). Hauteur du tube ≈ 15 cm.

### Fiche `viscosimetre-a-chute-de-bille__Q1__002`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse : N/(m·m·s^−1) = N·m^−2·s.
    → à la place, l'élève commet cette erreur : Oublie que α est en m.

### Fiche `viscosimetre-a-chute-de-bille__Q1__003`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__004`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__005`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC = f/(α·v).
    → à la place, l'élève commet cette erreur : Écrit ηC = f·α·v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__006`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse : N/(m·m·s^−1) = N·m^−2·s.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `viscosimetre-a-chute-de-bille__Q1__007`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__008`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC = f/(α·v).
    → à la place, l'élève commet cette erreur : Écrit ηC = f·α·v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__009`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC = f/(α·v).
    → à la place, l'élève commet cette erreur : Écrit ηC = f·α·v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse : N/(m·m·s^−1) = N·m^−2·s.
    → à la place, l'élève commet cette erreur : Oublie que α est en m.

### Fiche `viscosimetre-a-chute-de-bille__Q1__010`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC = f/(α·v).
    → à la place, l'élève commet cette erreur : Écrit ηC = f·α·v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse : N/(m·m·s^−1) = N·m^−2·s.
    → à la place, l'élève commet cette erreur : Oublie que α est en m.

### Fiche `viscosimetre-a-chute-de-bille__Q1__011`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__012`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse : N/(m·m·s^−1) = N·m^−2·s.
    → à la place, l'élève commet cette erreur : Oublie que α est en m.

### Fiche `viscosimetre-a-chute-de-bille__Q1__013`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC = f/(α·v).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__014`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__015`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC = f/(α·v).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__016`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ηC = f/(α·v).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse : N/(m·m·s^−1) = N·m^−2·s.

### Fiche `viscosimetre-a-chute-de-bille__Q1__017`
Question Q1 (0,5 pt) : Montrer, par un raisonnement sur les unités, que ηC s'exprime en N·m^−2·s.
Corrigé (pour toi seulement) : f = α·ηC·v ⇒ ηC = f/(α·v) : N/(m × m·s^−1) = N·m^−2·s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ηC = f/(α·v).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Analyse : N/(m·m·s^−1) = N·m^−2·s.
    → à la place, l'élève commet cette erreur : Oublie que α est en m.

### Fiche `viscosimetre-a-chute-de-bille__Q2__002`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.

### Fiche `viscosimetre-a-chute-de-bille__Q2__003`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Dit qu'elle diminue.

### Fiche `viscosimetre-a-chute-de-bille__Q2__004`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmente, car proportionnelle à v.

### Fiche `viscosimetre-a-chute-de-bille__Q2__005`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Dit qu'elle diminue.

### Fiche `viscosimetre-a-chute-de-bille__Q2__006`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmente, car proportionnelle à v.

### Fiche `viscosimetre-a-chute-de-bille__Q2__007`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmente, car proportionnelle à v.

### Fiche `viscosimetre-a-chute-de-bille__Q2__008`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Dit qu'elle diminue.

### Fiche `viscosimetre-a-chute-de-bille__Q2__009`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Dit qu'elle diminue.

### Fiche `viscosimetre-a-chute-de-bille__Q2__010`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Dit qu'elle diminue.

### Fiche `viscosimetre-a-chute-de-bille__Q2__011`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `viscosimetre-a-chute-de-bille__Q2__012`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `viscosimetre-a-chute-de-bille__Q2__013`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmente, car proportionnelle à v.

### Fiche `viscosimetre-a-chute-de-bille__Q2__014`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmente, car proportionnelle à v.

### Fiche `viscosimetre-a-chute-de-bille__Q2__015`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `viscosimetre-a-chute-de-bille__Q2__016`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Dit qu'elle diminue.

### Fiche `viscosimetre-a-chute-de-bille__Q2__017`
Question Q2 (0,25 pt) : Préciser, en justifiant, si la force de frottement augmente ou diminue quand la vitesse augmente.
Corrigé (pour toi seulement) : f = α·ηC·v avec α et ηC constants positifs : f augmente avec v (proportionnelle).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmente, car proportionnelle à v.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `viscosimetre-a-chute-de-bille__Q4__002`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : somme des forces nulle.
    → à la place, l'élève commet cette erreur : Utilise m·a ≠ 0 en régime permanent.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection : P = PA + f.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = ρb·Vb et expression finale.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `viscosimetre-a-chute-de-bille__Q4__003`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : somme des forces nulle.
    → à la place, l'élève commet cette erreur : Utilise m·a ≠ 0 en régime permanent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : P = PA + f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__004`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Principe d'inertie : somme des forces nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : P = PA + f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.

### Fiche `viscosimetre-a-chute-de-bille__Q4__005`
Question Q4 (0,75 pt) : Montrer que vlim vérifie α·ηC·vlim = (4/3)π·r³·g·(ρb − ρh).
Corrigé (pour toi seulement) : Mouvement rectiligne uniforme ⇒ P + PA + f = 0 ⇒ m·g = ρh·Vb·g + α·ηC·vlim, avec m = ρb·Vb ⇒ α·ηC·vlim = Vb·g·(ρb − ρh) = (4/3)π·r³·g·(ρb − ρh).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Principe d'inertie : somme des forces nulle.
    → à la place, l'élève commet cette erreur : Utilise m·a ≠ 0 en régime permanent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection : P = PA + f.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = ρb·Vb et expression finale.
