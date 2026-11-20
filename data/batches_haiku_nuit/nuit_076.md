# Lot 076 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_076.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-physique-au-service-du-vigneron__Q5__010`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : τ (figure 5), puis C, puis h (figure 6).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = 0,63·E ≈ 3,15 V.
    → à la place, l'élève commet cette erreur : Utilise 37 % de E (méthode de la décharge).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 0,11 s.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R ≈ 18 nF.
    → à la place, l'élève commet cette erreur : Calcule C = R·τ.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : htest ≈ 12 cm.
    → à la place, l'élève commet cette erreur : Résultat sans unité.

### Fiche `la-physique-au-service-du-vigneron__Q5__011`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__012`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__013`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture sur la figure 6.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__014`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : τ (figure 5), puis C, puis h (figure 6).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 0,11 s.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__015`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Démarche : τ (figure 5), puis C, puis h (figure 6).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 0,11 s.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture sur la figure 6.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__016`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : uC(τ) = 0,63·E ≈ 3,15 V.
    → à la place, l'élève commet cette erreur : Utilise 37 % de E (méthode de la décharge).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = τ/R ≈ 18 nF.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture sur la figure 6.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q5__017`
Question Q5 (1,5 pt) : À l'aide des figures 5 et 6, déterminer la hauteur htest de liquide de la première expérience. (Résolution de problème.)
Corrigé (pour toi seulement) : À t = τ, uC = 0,63·E = 3,15 V ; lecture τ ≈ 0,11 s. C = τ/R = 0,11/6,0×10^6 ≈ 1,8×10^−8 F = 18 nF. Sur la figure 6 : h ≈ 12 cm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Démarche : τ (figure 5), puis C, puis h (figure 6).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : uC(τ) = 0,63·E ≈ 3,15 V.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ ≈ 0,11 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = τ/R ≈ 18 nF.
    → à la place, l'élève commet cette erreur : Calcule C = R·τ.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture sur la figure 6.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : htest ≈ 12 cm.

### Fiche `la-physique-au-service-du-vigneron__Q6__002`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q6__003`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'air extérieur vers le jus.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-physique-au-service-du-vigneron__Q6__004`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q6__005`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q6__006`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q6__007`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q6__008`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'air extérieur vers le jus.
    → à la place, l'élève commet cette erreur : Du jus vers l'extérieur.

### Fiche `la-physique-au-service-du-vigneron__Q6__009`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q6__010`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q6__011`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'air extérieur vers le jus.
    → à la place, l'élève commet cette erreur : Du jus vers l'extérieur.

### Fiche `la-physique-au-service-du-vigneron__Q6__012`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q6__013`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'air extérieur vers le jus.
    → à la place, l'élève commet cette erreur : Du jus vers l'extérieur.

### Fiche `la-physique-au-service-du-vigneron__Q6__014`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q6__015`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'air extérieur vers le jus.
    → à la place, l'élève commet cette erreur : Du jus vers l'extérieur.

### Fiche `la-physique-au-service-du-vigneron__Q6__016`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'air extérieur vers le jus.
    → à la place, l'élève commet cette erreur : Du jus vers l'extérieur.

### Fiche `la-physique-au-service-du-vigneron__Q6__017`
Question Q6 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique entre le jus (18 °C) et l'air extérieur (22 °C).
Corrigé (pour toi seulement) : θjus < θext : le transfert se fait spontanément du corps chaud (air extérieur) vers le corps froid (jus).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Pas de justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'air extérieur vers le jus.

### Fiche `la-physique-au-service-du-vigneron__Q7__002`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΦP ≈ 432 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.

### Fiche `la-physique-au-service-du-vigneron__Q7__003`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΦP ≈ 432 W.
    → à la place, l'élève commet cette erreur : Oublie la surface S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `la-physique-au-service-du-vigneron__Q7__004`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΦP ≈ 432 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `la-physique-au-service-du-vigneron__Q7__005`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΦP ≈ 432 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `la-physique-au-service-du-vigneron__Q7__006`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΦP ≈ 432 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `la-physique-au-service-du-vigneron__Q7__007`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΦP ≈ 432 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.

### Fiche `la-physique-au-service-du-vigneron__Q7__008`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΦP ≈ 432 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.

### Fiche `la-physique-au-service-du-vigneron__Q7__009`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΦP ≈ 432 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.

### Fiche `la-physique-au-service-du-vigneron__Q7__010`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΦP ≈ 432 W.
    → à la place, l'élève commet cette erreur : Utilise des températures en K pour l'une seulement.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `la-physique-au-service-du-vigneron__Q7__011`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΦP ≈ 432 W.
    → à la place, l'élève commet cette erreur : Oublie la surface S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.

### Fiche `la-physique-au-service-du-vigneron__Q7__012`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΦP ≈ 432 W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.

### Fiche `la-physique-au-service-du-vigneron__Q7__013`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΦP ≈ 432 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W.

### Fiche `la-physique-au-service-du-vigneron__Q7__014`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΦP ≈ 432 W.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `la-physique-au-service-du-vigneron__Q7__015`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΦP ≈ 432 W.
    → à la place, l'élève commet cette erreur : Oublie la surface S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `la-physique-au-service-du-vigneron__Q7__016`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΦP ≈ 432 W.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `la-physique-au-service-du-vigneron__Q7__017`
Question Q7 (0,5 pt) : Calculer le flux thermique ΦP à travers les parois.
Corrigé (pour toi seulement) : ΦP = 12×9×(22 − 18) = 432 W ≈ 4×10^2 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΦP ≈ 432 W.
    → à la place, l'élève commet cette erreur : Oublie la surface S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `la-physique-au-service-du-vigneron__Q8__002`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PF ≈ 277 W.

### Fiche `la-physique-au-service-du-vigneron__Q8__003`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mjus = ρ·V = 2 180 kg.
    → à la place, l'élève commet cette erreur : Prend mjus = 2 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `la-physique-au-service-du-vigneron__Q8__004`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mjus = ρ·V = 2 180 kg.
    → à la place, l'élève commet cette erreur : Prend mjus = 2 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Divise par 0,127.

### Fiche `la-physique-au-service-du-vigneron__Q8__005`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PF ≈ 277 W.

### Fiche `la-physique-au-service-du-vigneron__Q8__006`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Divise par 0,127.

### Fiche `la-physique-au-service-du-vigneron__Q8__007`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mjus = ρ·V = 2 180 kg.
    → à la place, l'élève commet cette erreur : Prend mjus = 2 kg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PF ≈ 277 W.

### Fiche `la-physique-au-service-du-vigneron__Q8__008`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Divise par 0,127.

### Fiche `la-physique-au-service-du-vigneron__Q8__009`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mjus = ρ·V = 2 180 kg.
    → à la place, l'élève commet cette erreur : Prend mjus = 2 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `la-physique-au-service-du-vigneron__Q8__010`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PF ≈ 277 W.
    → à la place, l'élève commet cette erreur : Divise par 0,127.

### Fiche `la-physique-au-service-du-vigneron__Q8__011`
Question Q8 (0,5 pt) : Calculer la puissance PF dégagée par la fermentation dans la cuve pleine.
Corrigé (pour toi seulement) : mjus = ρ·V = 1 090×2 = 2 180 kg ; PF = 0,127×2 180 ≈ 277 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mjus = ρ·V = 2 180 kg.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PF ≈ 277 W.
