# Lot 174 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_174.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `utilisation-medicale-du-technetium__Q10__014`
Question Q10 (0,75 pt) : Déterminer la durée pendant laquelle le patient doit respecter les précautions (activité > 3 % de A0).
Corrigé (pour toi seulement) : A0·e^(−λt) = 0,03·A0 ⇒ t = −ln(0,03)/λ = −ln(0,03)×6 h/ln2 ≈ 30 h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition A = 0,03·A0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,03)·t1/2/ln2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 30 h.

### Fiche `utilisation-medicale-du-technetium__Q10__015`
Question Q10 (0,75 pt) : Déterminer la durée pendant laquelle le patient doit respecter les précautions (activité > 3 % de A0).
Corrigé (pour toi seulement) : A0·e^(−λt) = 0,03·A0 ⇒ t = −ln(0,03)/λ = −ln(0,03)×6 h/ln2 ≈ 30 h.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition A = 0,03·A0.
    → à la place, l'élève commet cette erreur : Utilise 3 au lieu de 0,03.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = −ln(0,03)·t1/2/ln2.
    → à la place, l'élève commet cette erreur : Oublie le signe moins (durée négative).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 30 h.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `utilisation-medicale-du-technetium__Q10__016`
Question Q10 (0,75 pt) : Déterminer la durée pendant laquelle le patient doit respecter les précautions (activité > 3 % de A0).
Corrigé (pour toi seulement) : A0·e^(−λt) = 0,03·A0 ⇒ t = −ln(0,03)/λ = −ln(0,03)×6 h/ln2 ≈ 30 h.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition A = 0,03·A0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = −ln(0,03)·t1/2/ln2.
    → à la place, l'élève commet cette erreur : Oublie le signe moins (durée négative).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 30 h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `utilisation-medicale-du-technetium__Q10__017`
Question Q10 (0,75 pt) : Déterminer la durée pendant laquelle le patient doit respecter les précautions (activité > 3 % de A0).
Corrigé (pour toi seulement) : A0·e^(−λt) = 0,03·A0 ⇒ t = −ln(0,03)/λ = −ln(0,03)×6 h/ln2 ≈ 30 h.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition A = 0,03·A0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,03)·t1/2/ln2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 30 h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `utilisation-medicale-du-technetium__Q11__002`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification de l'inconvénient avec les données.

### Fiche `utilisation-medicale-du-technetium__Q11__003`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification de l'inconvénient avec les données.

### Fiche `utilisation-medicale-du-technetium__Q11__004`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `utilisation-medicale-du-technetium__Q11__005`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `utilisation-medicale-du-technetium__Q11__006`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage justifié (une seule injection).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.

### Fiche `utilisation-medicale-du-technetium__Q11__007`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient identifié.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Inconvénient non justifié.

### Fiche `utilisation-medicale-du-technetium__Q11__008`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage justifié (une seule injection).
    → à la place, l'élève commet cette erreur : Présente la demi-vie plus longue comme un avantage sans nuance.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient identifié.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `utilisation-medicale-du-technetium__Q11__009`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage justifié (une seule injection).
    → à la place, l'élève commet cette erreur : Présente la demi-vie plus longue comme un avantage sans nuance.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient identifié.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Inconvénient non justifié.

### Fiche `utilisation-medicale-du-technetium__Q11__010`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage justifié (une seule injection).
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient identifié.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification de l'inconvénient avec les données.

### Fiche `utilisation-medicale-du-technetium__Q11__011`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage justifié (une seule injection).
    → à la place, l'élève commet cette erreur : Présente la demi-vie plus longue comme un avantage sans nuance.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient identifié.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Inconvénient non justifié.

### Fiche `utilisation-medicale-du-technetium__Q11__012`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `utilisation-medicale-du-technetium__Q11__013`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage justifié (une seule injection).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient identifié.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification de l'inconvénient avec les données.

### Fiche `utilisation-medicale-du-technetium__Q11__014`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient identifié.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `utilisation-medicale-du-technetium__Q11__015`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient identifié.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Inconvénient non justifié.

### Fiche `utilisation-medicale-du-technetium__Q11__016`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Avantage justifié (une seule injection).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Inconvénient identifié.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification de l'inconvénient avec les données.

### Fiche `utilisation-medicale-du-technetium__Q11__017`
Question Q11 (0,75 pt) : Identifier un avantage et un inconvénient du remplacement de Tc99 par Tl201.
Corrigé (pour toi seulement) : Avantage : une seule injection. Inconvénients : demi-vie beaucoup plus longue (précautions plus longues), photons plus énergétiques, examen beaucoup plus cher.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Avantage justifié (une seule injection).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Inconvénient identifié.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification de l'inconvénient avec les données.
    → à la place, l'élève commet cette erreur : Inconvénient non justifié.

### Fiche `utilisation-medicale-du-technetium__Q1__002`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__003`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__004`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__005`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__006`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 42 protons et 57 neutrons.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `utilisation-medicale-du-technetium__Q1__007`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__008`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__009`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 42 protons et 57 neutrons.
    → à la place, l'élève commet cette erreur : 99 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__010`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 42 protons et 57 neutrons.
    → à la place, l'élève commet cette erreur : 99 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__011`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__012`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__013`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 42 protons et 57 neutrons.
    → à la place, l'élève commet cette erreur : 99 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__014`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 42 protons et 57 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__015`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 42 protons et 57 neutrons.
    → à la place, l'élève commet cette erreur : 99 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__016`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 42 protons et 57 neutrons.
    → à la place, l'élève commet cette erreur : 99 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q1__017`
Question Q1 (0,25 pt) : Donner la composition du noyau de molybdène 99.
Corrigé (pour toi seulement) : 42 protons et 57 neutrons.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 42 protons et 57 neutrons.
    → à la place, l'élève commet cette erreur : 99 neutrons.

### Fiche `utilisation-medicale-du-technetium__Q2__002`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux isotopes stables du molybdène correctement cités.
    → à la place, l'élève commet cette erreur : Cite Tc99 (même nombre de masse).

### Fiche `utilisation-medicale-du-technetium__Q2__003`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.

### Fiche `utilisation-medicale-du-technetium__Q2__004`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux isotopes stables du molybdène correctement cités.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `utilisation-medicale-du-technetium__Q2__005`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux isotopes stables du molybdène correctement cités.
    → à la place, l'élève commet cette erreur : Cite Tc99 (même nombre de masse).

### Fiche `utilisation-medicale-du-technetium__Q2__006`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux isotopes stables du molybdène correctement cités.
    → à la place, l'élève commet cette erreur : Cite Tc99 (même nombre de masse).

### Fiche `utilisation-medicale-du-technetium__Q2__007`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.

### Fiche `utilisation-medicale-du-technetium__Q2__008`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux isotopes stables du molybdène correctement cités.
    → à la place, l'élève commet cette erreur : Cite un isotope instable.

### Fiche `utilisation-medicale-du-technetium__Q2__009`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.

### Fiche `utilisation-medicale-du-technetium__Q2__010`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.

### Fiche `utilisation-medicale-du-technetium__Q2__011`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.

### Fiche `utilisation-medicale-du-technetium__Q2__012`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux isotopes stables du molybdène correctement cités.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `utilisation-medicale-du-technetium__Q2__013`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.

### Fiche `utilisation-medicale-du-technetium__Q2__014`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux isotopes stables du molybdène correctement cités.
    → à la place, l'élève commet cette erreur : Cite Tc99 (même nombre de masse).

### Fiche `utilisation-medicale-du-technetium__Q2__015`
Question Q2 (0,5 pt) : Définir des noyaux isotopes et citer deux isotopes stables du molybdène 99.
Corrigé (pour toi seulement) : Même nombre de protons, nombre de neutrons différent. Par exemple Mo95, Mo96, Mo97 ou Mo98.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Deux isotopes stables du molybdène correctement cités.
