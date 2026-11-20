# Lot 074 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_074.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La physique au service du vigneron
Contexte et données : Partie 1, capteur de niveau capacitif : une tige conductrice isolée trempe dans le jus conducteur et forme un condensateur plan. Montage de laboratoire : feuille d'aluminium de largeur ℓ = 41 cm, isolant d'épaisseur e = 80 µm, contact avec le liquide sur une hauteur h. SC = h·ℓ ; C = ε·SC/e. Circuit de charge : E = 5,0 V, R = 6,0×10^6 Ω, condensateur initialement déchargé, interrupteur basculé en position 2 à t = 0. Lectures : figure 5, uC atteint 0,63×E = 3,15 V à t ≈ 0,11 s ; figure 6, droite C(h) : C = 18 nF correspond à h = 12 cm. Partie 2 : θjus = 18 °C ; θext = 22 °C ; cuve V = 2 m³, S = 9 m² ; PF = 0,127·mjus (W, kg) ; ΦP = A·S·(θext − θjus), A = 12 W·m^−2·K^−1 ; ρjus = 1 090 kg/m³ ; CJ·Δθ = (ΦP + P + PF)·Δt. Partie 3, mustimètre : poussée d'Archimède πA = ρ·V·g ; m0 = 55 g ; tube large immergé V0 = 49 mL ; tube fin de section ST = 5×10^−5 m², hauteur immergée hT ; plage de mesure hT de 1 cm à 14 cm.

### Fiche `la-physique-au-service-du-vigneron__Q13__006`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__007`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__008`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ≈ 9,8×10^2 kg/m³.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-physique-au-service-du-vigneron__Q13__009`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__010`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ≈ 9,8×10^2 kg/m³.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `la-physique-au-service-du-vigneron__Q13__011`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__012`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ≈ 9,8×10^2 kg/m³.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `la-physique-au-service-du-vigneron__Q13__013`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
    → à la place, l'élève commet cette erreur : Utilise hT = 1 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (g → kg, mL → m³, cm → m).
    → à la place, l'élève commet cette erreur : Mélange mL et m³.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ≈ 9,8×10^2 kg/m³.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-physique-au-service-du-vigneron__Q13__014`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__015`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
    → à la place, l'élève commet cette erreur : Utilise hT = 1 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__016`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ↔ hT maximale = 14 cm.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (g → kg, mL → m³, cm → m).
    → à la place, l'élève commet cette erreur : Mélange mL et m³.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρmin ≈ 9,8×10^2 kg/m³.

### Fiche `la-physique-au-service-du-vigneron__Q13__017`
Question Q13 (0,75 pt) : Déterminer la masse volumique minimale ρjus,min mesurable (hT de 1 à 14 cm).
Corrigé (pour toi seulement) : ρmin correspond à hT max = 14 cm : ρmin = m0/(V0 + ST·hT) = 55×10^−3/(49×10^−6 + 5×10^−5×0,14) ≈ 9,8×10^2 kg/m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ↔ hT maximale = 14 cm.
    → à la place, l'élève commet cette erreur : Utilise hT = 1 cm.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (g → kg, mL → m³, cm → m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρmin ≈ 9,8×10^2 kg/m³.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-physique-au-service-du-vigneron__Q14__002`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρjus < ρmin.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__003`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρjus < ρmin.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__004`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
    → à la place, l'élève commet cette erreur : Dit que le mustimètre remonte.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des graduations impossible.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-physique-au-service-du-vigneron__Q14__005`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__006`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des graduations impossible.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `la-physique-au-service-du-vigneron__Q14__007`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
    → à la place, l'élève commet cette erreur : Dit que le mustimètre remonte.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__008`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρjus < ρmin.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__009`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρjus < ρmin.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des graduations impossible.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur l'impossibilité de la mesure.

### Fiche `la-physique-au-service-du-vigneron__Q14__010`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__011`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__012`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__013`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
    → à la place, l'élève commet cette erreur : Dit que le mustimètre remonte.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des graduations impossible.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur l'impossibilité de la mesure.

### Fiche `la-physique-au-service-du-vigneron__Q14__014`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ρjus < ρmin.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
    → à la place, l'élève commet cette erreur : Dit que le mustimètre remonte.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__015`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__016`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q14__017`
Question Q14 (0,75 pt) : Expliquer le problème rencontré avec un jus trop fermenté (masse volumique plus faible).
Corrigé (pour toi seulement) : La masse volumique devient inférieure à ρmin : la hauteur immergée dépasserait 14 cm, le tube fin serait entièrement immergé et la lecture impossible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρjus < ρmin.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : hT > 14 cm : le mustimètre s'enfonce complètement.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des graduations impossible.

### Fiche `la-physique-au-service-du-vigneron__Q1__002`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Dit que le liquide doit être isolant pour séparer les armatures.

### Fiche `la-physique-au-service-du-vigneron__Q1__003`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le liquide constitue une armature, qui doit être conductrice.

### Fiche `la-physique-au-service-du-vigneron__Q1__004`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `la-physique-au-service-du-vigneron__Q1__005`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le liquide constitue une armature, qui doit être conductrice.

### Fiche `la-physique-au-service-du-vigneron__Q1__006`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Dit que le liquide doit être isolant pour séparer les armatures.

### Fiche `la-physique-au-service-du-vigneron__Q1__007`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `la-physique-au-service-du-vigneron__Q1__008`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le liquide constitue une armature, qui doit être conductrice.

### Fiche `la-physique-au-service-du-vigneron__Q1__009`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le liquide constitue une armature, qui doit être conductrice.

### Fiche `la-physique-au-service-du-vigneron__Q1__010`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le liquide constitue une armature, qui doit être conductrice.

### Fiche `la-physique-au-service-du-vigneron__Q1__011`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le liquide constitue une armature, qui doit être conductrice.

### Fiche `la-physique-au-service-du-vigneron__Q1__012`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `la-physique-au-service-du-vigneron__Q1__013`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Dit que le liquide doit être isolant pour séparer les armatures.

### Fiche `la-physique-au-service-du-vigneron__Q1__014`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Dit que le liquide doit être isolant pour séparer les armatures.

### Fiche `la-physique-au-service-du-vigneron__Q1__015`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Le liquide constitue une armature, qui doit être conductrice.

### Fiche `la-physique-au-service-du-vigneron__Q1__016`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Dit que le liquide doit être isolant pour séparer les armatures.

### Fiche `la-physique-au-service-du-vigneron__Q1__017`
Question Q1 (0,25 pt) : Expliquer pourquoi ce capteur ne peut pas être utilisé dans un liquide isolant.
Corrigé (pour toi seulement) : Le liquide joue le rôle d'une armature du condensateur : il doit être conducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le liquide constitue une armature, qui doit être conductrice.
    → à la place, l'élève commet cette erreur : Dit que le liquide doit être isolant pour séparer les armatures.

### Fiche `la-physique-au-service-du-vigneron__Q2__002`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q2__003`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Affirme sans utiliser la relation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C augmente avec h.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-physique-au-service-du-vigneron__Q2__004`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = ε·h·ℓ/e.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C augmente avec h.

### Fiche `la-physique-au-service-du-vigneron__Q2__005`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Affirme sans utiliser la relation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C augmente avec h.
    → à la place, l'élève commet cette erreur : Conclut que C diminue.

### Fiche `la-physique-au-service-du-vigneron__Q2__006`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = ε·h·ℓ/e.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C augmente avec h.
    → à la place, l'élève commet cette erreur : Conclut que C diminue.

### Fiche `la-physique-au-service-du-vigneron__Q2__007`
Question Q2 (0,5 pt) : Préciser si C augmente ou diminue quand la hauteur h de liquide augmente.
Corrigé (pour toi seulement) : C = ε·h·ℓ/e, avec ε, ℓ et e constants : C est proportionnelle à h, donc C augmente.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = ε·h·ℓ/e.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C augmente avec h.
