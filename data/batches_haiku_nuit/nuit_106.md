# Lot 106 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_106.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le réfrigérateur
Contexte et données : Partie 1 : bouteille d'eau S, VS = 1,5 L, ρS = 1,00 kg/L, cS = 4,18×10^3 J·K^−1·kg^−1, θidéale = 16 °C. Loi de Newton : Φ = α·(θréfri − θ(t)) reçu par S, α = 0,50 W/K. Modèle : θ(t) = A·e^(−t/τ) + B. Lectures sur la figure 1 : θ(0) ≈ 20,5 °C, asymptote ≈ 7,0 °C, la tangente à l'origine coupe l'asymptote à t ≈ 12×10^3 s. Équation différentielle : dθ/dt + θ/τ = θréfri/τ, avec τ = ρS·VS·cS/α. Solution : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec θ0 = 20,4 °C et θréfri = 6,8 °C. Partie 2 : air assimilé à un gaz parfait, PV = nRT, R = 8,314 J·K^−1·mol^−1, Vréfri = 0,15 m³, Tamb = 293 K, Pamb = 1 009,1×10^2 Pa, g = 9,8 N/kg ; porte fermée : système fermé ; température stabilisée à 277 K ; pression réellement mesurée à 277 K ≈ 1 009,1×10^2 Pa. Figure 2 : 3 s après la fermeture, Pintérieure ≈ 1 008,55×10^2 Pa. Porte assimilée à une plaque de surface 1,2 m².

### Fiche `le-refrigerateur__Q9__006`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf = P0·Tf/T0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf ≈ 9,54×10^4 Pa.

### Fiche `le-refrigerateur__Q9__007`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf = P0·Tf/T0.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf ≈ 9,54×10^4 Pa.

### Fiche `le-refrigerateur__Q9__008`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf = P0·Tf/T0.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf ≈ 9,54×10^4 Pa.

### Fiche `le-refrigerateur__Q9__009`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf = P0·Tf/T0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf ≈ 9,54×10^4 Pa.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-refrigerateur__Q9__010`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf = P0·Tf/T0.
    → à la place, l'élève commet cette erreur : Pf = P0·T0/Tf (pression qui augmente).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf ≈ 9,54×10^4 Pa.
    → à la place, l'élève commet cette erreur : Températures converties en °C.

### Fiche `le-refrigerateur__Q9__011`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf = P0·Tf/T0.
    → à la place, l'élève commet cette erreur : Pf = P0·T0/Tf (pression qui augmente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf ≈ 9,54×10^4 Pa.

### Fiche `le-refrigerateur__Q9__012`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf = P0·Tf/T0.
    → à la place, l'élève commet cette erreur : Pf = P0·T0/Tf (pression qui augmente).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf ≈ 9,54×10^4 Pa.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-refrigerateur__Q9__013`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf = P0·Tf/T0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf ≈ 9,54×10^4 Pa.
    → à la place, l'élève commet cette erreur : Températures converties en °C.

### Fiche `le-refrigerateur__Q9__014`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf = P0·Tf/T0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf ≈ 9,54×10^4 Pa.

### Fiche `le-refrigerateur__Q9__015`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf = P0·Tf/T0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf ≈ 9,54×10^4 Pa.

### Fiche `le-refrigerateur__Q9__016`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf = P0·Tf/T0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf ≈ 9,54×10^4 Pa.

### Fiche `le-refrigerateur__Q9__017`
Question Q9 (0,5 pt) : Calculer la pression finale Pfinale à 277 K dans ce modèle.
Corrigé (pour toi seulement) : P0/T0 = Pf/Tf ⇒ Pf = 1 009,1×10^2×277/293 ≈ 9,54×10^4 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pf = P0·Tf/T0.
    → à la place, l'élève commet cette erreur : Pf = P0·T0/Tf (pression qui augmente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pf ≈ 9,54×10^4 Pa.

---
## Exercice : Le satellite TESS
Contexte et données : Système TOI 270 : étoile E et exoplanètes 1 et 2 en orbites circulaires uniformes. G = 6,67×10^−11 SI ; petits angles : sin α ≈ tan α ≈ α. Données : R1 = 6,77×10^6 km ; R2 = 1,08×10^7 km ; T2 = 11,4 jours ; rE = 2,63×10^5 km ; ME = 7,68×10^29 kg. Référentiel centré sur E, galiléen ; repère de Frenet (P, uT, uN), uN dirigé vers E. Transit de l'exoplanète 1 : ΔPlum = (r1/rE)² ; lecture sur la figure 3 : ΔPlum ≈ 0,004 ; le transit (angle α balayé) dure environ 0,8 h ; figure 2 : sin α = (r1 + rE)/R1.

### Fiche `le-satellite-tess__Q1__002`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·M2·ME/R2².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Écrit −uN.

### Fiche `le-satellite-tess__Q1__003`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN (vers l'étoile).

### Fiche `le-satellite-tess__Q1__004`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·M2·ME/R2².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-satellite-tess__Q1__005`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
    → à la place, l'élève commet cette erreur : R2 non élevé au carré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Écrit −uN.

### Fiche `le-satellite-tess__Q1__006`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
    → à la place, l'élève commet cette erreur : R2 non élevé au carré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-satellite-tess__Q1__007`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).

### Fiche `le-satellite-tess__Q1__008`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
    → à la place, l'élève commet cette erreur : R2 non élevé au carré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Écrit −uN.

### Fiche `le-satellite-tess__Q1__009`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
    → à la place, l'élève commet cette erreur : R2 non élevé au carré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `le-satellite-tess__Q1__010`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).

### Fiche `le-satellite-tess__Q1__011`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·M2·ME/R2².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-satellite-tess__Q1__012`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-satellite-tess__Q1__013`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·M2·ME/R2².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN (vers l'étoile).

### Fiche `le-satellite-tess__Q1__014`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·M2·ME/R2².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN (vers l'étoile).

### Fiche `le-satellite-tess__Q1__015`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·M2·ME/R2².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN (vers l'étoile).

### Fiche `le-satellite-tess__Q1__016`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
    → à la place, l'élève commet cette erreur : R2 non élevé au carré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Écrit −uN.

### Fiche `le-satellite-tess__Q1__017`
Question Q1 (0,5 pt) : Exprimer la force gravitationnelle F exercée par E sur l'exoplanète 2 en fonction de M2, ME, G, R2 et uN.
Corrigé (pour toi seulement) : F = G·M2·ME/R2² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·M2·ME/R2².
    → à la place, l'élève commet cette erreur : R2 non élevé au carré.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN (vers l'étoile).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `le-satellite-tess__Q2__002`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélération normale v²/R2 dans le repère de Frenet.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = √(G·ME/R2).
    → à la place, l'élève commet cette erreur : v2 = √(G·ME/R2²).

### Fiche `le-satellite-tess__Q2__003`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q2__004`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q2__005`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = √(G·ME/R2).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-satellite-tess__Q2__006`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton appliquée (système, référentiel).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q2__007`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q2__008`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton appliquée (système, référentiel).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q2__009`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q2__010`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton appliquée (système, référentiel).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q2__011`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q2__012`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton appliquée (système, référentiel).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = √(G·ME/R2).
    → à la place, l'élève commet cette erreur : v2 = √(G·ME/R2²).

### Fiche `le-satellite-tess__Q2__013`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélération normale v²/R2 dans le repère de Frenet.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = √(G·ME/R2).
    → à la place, l'élève commet cette erreur : v2 = √(G·ME/R2²).

### Fiche `le-satellite-tess__Q2__014`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélération normale v²/R2 dans le repère de Frenet.
    → à la place, l'élève commet cette erreur : Écrit aN = v/R2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = √(G·ME/R2).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `le-satellite-tess__Q2__015`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélération normale v²/R2 dans le repère de Frenet.
    → à la place, l'élève commet cette erreur : Écrit aN = v/R2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = √(G·ME/R2).
    → à la place, l'élève commet cette erreur : v2 = √(G·ME/R2²).

### Fiche `le-satellite-tess__Q2__016`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton appliquée (système, référentiel).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélération normale v²/R2 dans le repère de Frenet.
    → à la place, l'élève commet cette erreur : Écrit aN = v/R2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q2__017`
Question Q2 (0,75 pt) : Avec la deuxième loi de Newton, établir l'expression de la vitesse v2 en fonction de G, ME et R2.
Corrigé (pour toi seulement) : Système {exoplanète 2}, référentiel galiléen : M2·a = F ⇒ a = G·ME/R2² · uN. Dans Frenet, aN = v2²/R2 ⇒ v2² = G·ME/R2 ⇒ v2 = √(G·ME/R2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton appliquée (système, référentiel).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélération normale v²/R2 dans le repère de Frenet.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = √(G·ME/R2).

### Fiche `le-satellite-tess__Q3__002`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = 2πR2/T2.
    → à la place, l'élève commet cette erreur : v2 = πR2/T2 (oubli du 2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q3__003`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = 2πR2/T2.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise au carré et isolement de ME.
    → à la place, l'élève commet cette erreur : Oublie d'élever 2π au carré.

### Fiche `le-satellite-tess__Q3__004`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de v2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q3__005`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de v2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q3__006`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de v2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q3__007`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise au carré et isolement de ME.
    → à la place, l'élève commet cette erreur : Oublie d'élever 2π au carré.
