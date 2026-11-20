# Lot 013 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_013.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Bilan thermique d'un avion en altitude de croisière
Contexte et données : Fuselage modélisé par un cylindre creux : L = 60 m ; r = 2,8 m ; V(air) = 1,4×10^3 m³ ; e = 0,30 m ; λ = 0,030 W·m^−1·K^−1 ; Tint = 20 °C ; Text = −53 °C ; capacité thermique de l'habitacle C = 1,9×10^6 J/K ; cair = 1,0×10^3 J·kg^−1·K^−1 ; ρair = 1,3 kg/m³ ; Rth = e/(2π·λ·r·L) ; ΔT = Rth·Φ. Transferts aux extrémités négligés, régime permanent. Les passagers fournissent Ppass = 14 kW à l'air de l'habitacle ; PCVC = puissance apportée par le dispositif de chauffage, ventilation et climatisation.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__012`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe négatif.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__013`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe négatif.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kW (ou W).
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__014`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC ≈ −6,3 kW.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe négatif.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Climatisation.
    → à la place, l'élève commet cette erreur : Conclut chauffage.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kW (ou W).
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__015`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe négatif.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__016`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe négatif.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Climatisation.
    → à la place, l'élève commet cette erreur : Conclut chauffage.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__017`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe négatif.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité kW (ou W).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__002`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance nette reçue : 6,3 kW.
    → à la place, l'élève commet cette erreur : Utilise 14 kW sans retirer les pertes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Tdéf ≈ 32 à 33 °C.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unités cohérentes (J, K/°C).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (inconfort des passagers).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__003`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unités cohérentes (J, K/°C).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (inconfort des passagers).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__004`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__005`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__006`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = Cair·(Tdéf − Tint).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unités cohérentes (J, K/°C).
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__007`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__008`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
    → à la place, l'élève commet cette erreur : Prend Δt = 1 (heure non convertie).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (inconfort des passagers).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__009`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__010`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance nette reçue : 6,3 kW.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = Cair·(Tdéf − Tint).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__011`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unités cohérentes (J, K/°C).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__012`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance nette reçue : 6,3 kW.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = Cair·(Tdéf − Tint).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__013`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance nette reçue : 6,3 kW.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = Cair·(Tdéf − Tint).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__014`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance nette reçue : 6,3 kW.
    → à la place, l'élève commet cette erreur : Utilise 14 kW sans retirer les pertes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = Cair·(Tdéf − Tint).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Tdéf ≈ 32 à 33 °C.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unités cohérentes (J, K/°C).
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__015`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Tdéf ≈ 32 à 33 °C.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unités cohérentes (J, K/°C).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (inconfort des passagers).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__016`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance nette reçue : 6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = Cair·(Tdéf − Tint).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (inconfort des passagers).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__017`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance nette reçue : 6,3 kW.
    → à la place, l'élève commet cette erreur : Utilise 14 kW sans retirer les pertes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unités cohérentes (J, K/°C).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

---
## Exercice : Cargo dirigeable
Contexte et données : Dirigeable : V = 180 000 m³ ; masse avant remplissage md = 65 t. Données : MHe = 4,0 g/mol ; R = 8,314 J·K^−1·mol^−1 ; T(K) = θ(°C) + 273 ; 1,0 bar = 1,0×10^5 Pa ; g = 9,8 m/s². Rempli d'hélium (gaz parfait) à P = 1,1 bar et θ = 25 °C. Propositions pour la poussée d'Archimède : Pa = ρair·V·g ; Pa = mair·V·g ; Pa = −ρair·V·g (vecteurs). Lecture sur la figure 1 : ρair(3 000 m) ≈ 0,87 kg/m³ ; ρair diminue avec l'altitude. Partie 2 : réservoir d'eau, diamètre en A dA = 3,0 m, sortie en B dB = 15 cm, ρeau = 1 000 kg/m³, H = zA − zB = 30 m ; Bernoulli : P + ½ρv² + ρgz = constante ; Dv = v·S ; pressions en A et B égales à la pression atmosphérique. Charge : morceau de bois de 8 t.

### Fiche `cargo-dirigeable__Q1__002`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = P·V·M/(R·T).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : bar → Pa, °C → K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__003`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : bar → Pa, °C → K.
    → à la place, l'élève commet cette erreur : Garde P en bar.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__004`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : bar → Pa, °C → K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__005`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : bar → Pa, °C → K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__006`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = P·V·M/(R·T).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : bar → Pa, °C → K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__007`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : bar → Pa, °C → K.
    → à la place, l'élève commet cette erreur : Utilise T = 25 sans conversion en K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,2×10^7 g = 32 t.
    → à la place, l'élève commet cette erreur : Résultat en g interprété comme des kg.

### Fiche `cargo-dirigeable__Q1__008`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : bar → Pa, °C → K.
    → à la place, l'élève commet cette erreur : Garde P en bar.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__009`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = P·V·M/(R·T).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : bar → Pa, °C → K.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,2×10^7 g = 32 t.
    → à la place, l'élève commet cette erreur : Résultat en g interprété comme des kg.

### Fiche `cargo-dirigeable__Q1__010`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : bar → Pa, °C → K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__011`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : bar → Pa, °C → K.
    → à la place, l'élève commet cette erreur : Garde P en bar.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,2×10^7 g = 32 t.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `cargo-dirigeable__Q1__012`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = P·V·M/(R·T).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : bar → Pa, °C → K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__013`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : bar → Pa, °C → K.
    → à la place, l'élève commet cette erreur : Utilise T = 25 sans conversion en K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__014`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : bar → Pa, °C → K.
    → à la place, l'élève commet cette erreur : Utilise T = 25 sans conversion en K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,2×10^7 g = 32 t.
    → à la place, l'élève commet cette erreur : Résultat en g interprété comme des kg.

### Fiche `cargo-dirigeable__Q1__015`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : bar → Pa, °C → K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__016`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = P·V·M/(R·T).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : bar → Pa, °C → K.
    → à la place, l'élève commet cette erreur : Garde P en bar.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q1__017`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = P·V·M/(R·T).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : bar → Pa, °C → K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q2__002`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__003`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__004`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__005`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).
    → à la place, l'élève commet cette erreur : Choisit ρair·V·g.

### Fiche `cargo-dirigeable__Q2__006`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__007`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__008`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__009`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__010`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).
    → à la place, l'élève commet cette erreur : Choisit ρair·V·g.

### Fiche `cargo-dirigeable__Q2__011`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).
    → à la place, l'élève commet cette erreur : Choisit sans justification.

### Fiche `cargo-dirigeable__Q2__012`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q2__013`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
