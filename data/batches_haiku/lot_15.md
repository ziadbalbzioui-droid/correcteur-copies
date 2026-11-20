# Lot 15 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_15.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `performances-des-bolometres-de-planck__Q3__000`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PT = −(T − TT)/Rcontact.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T > TT (thermostat plus froid).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `performances-des-bolometres-de-planck__Q3__001`
Question Q3 (0,75 pt) : Exprimer la puissance PT reçue par la partie sensible de la part du thermostat en fonction de T, TT et Rcontact. Justifier son signe.
Corrigé (pour toi seulement) : PT = −(T − TT)/Rcontact. Le thermostat est plus froid (T > TT) donc PT < 0 : la partie sensible cède de l'énergie au thermostat.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT = −(T − TT)/Rcontact.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T > TT (thermostat plus froid).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PT < 0 : énergie cédée par la partie sensible.
    → à la place, l'élève commet cette erreur : Interprète PT < 0 comme une énergie reçue.

### Fiche `performances-des-bolometres-de-planck__Q4__000`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme des puissances reçues × Δt.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.

### Fiche `performances-des-bolometres-de-planck__Q4__001`
Question Q4 (0,5 pt) : Exprimer le transfert thermique total Qtot pendant Δt en fonction de PCMB, T, TT, Δt et Rcontact.
Corrigé (pour toi seulement) : Qtot = (PCMB + PT)·Δt = (PCMB − (T − TT)/Rcontact)·Δt.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme des puissances reçues × Δt.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Qtot = (PCMB − (T − TT)/Rcontact)·Δt.

### Fiche `performances-des-bolometres-de-planck__Q5__000`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = W + Q avec les grandeurs nommées.
    → à la place, l'élève commet cette erreur : Écrit ΔU = W − Q sans convention.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q5__001`
Question Q5 (0,5 pt) : Énoncer le premier principe de la thermodynamique en précisant les grandeurs et leurs unités.
Corrigé (pour toi seulement) : ΔU = W + Q : variation d'énergie interne égale à la somme du travail et du transfert thermique reçus, toutes en joules.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = W + Q avec les grandeurs nommées.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité : joule.

### Fiche `performances-des-bolometres-de-planck__Q6__000`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : K·W^−1·J·K^−1 = J/W.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : τ = 1,5×10^−3 s.

### Fiche `performances-des-bolometres-de-planck__Q6__001`
Question Q6 (0,75 pt) : Montrer par analyse dimensionnelle que τ = Rcontact·Cbolo est un temps ; calculer sa valeur.
Corrigé (pour toi seulement) : K·W^−1 × J·K^−1 = J/W = J/(J·s^−1) = s. τ = 3,75×10^9×0,40×10^−12 = 1,5×10^−3 s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : K·W^−1·J·K^−1 = J/W.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : W = J/s donc unité s.
    → à la place, l'élève commet cette erreur : Ne conclut pas sur la seconde.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ = 1,5×10^−3 s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 (1,5 s).

### Fiche `performances-des-bolometres-de-planck__Q7__000`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = Rcontact·PCMB.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q7__001`
Question Q7 (0,75 pt) : Donner l'expression de T1 et sa valeur.
Corrigé (pour toi seulement) : En régime permanent (dT/dt = 0) : T(∞) = Rcontact·PCMB + TT ; or T(∞) = TT + T1 ⇒ T1 = Rcontact·PCMB = 3,75×10^9×7,82×10^−14 ≈ 2,93×10^−4 K.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Régime permanent ou limite t → ∞.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = Rcontact·PCMB.
    → à la place, l'élève commet cette erreur : T1 = PCMB/Rcontact.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 2,9×10^−4 K.

### Fiche `performances-des-bolometres-de-planck__Q8__000`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 5τ = 7,5 ms.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 14 ms.
    → à la place, l'élève commet cette erreur : Compare τ (et non 5τ) à 14 ms.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mesure fiable.

### Fiche `performances-des-bolometres-de-planck__Q8__001`
Question Q8 (0,75 pt) : Montrer que le bolomètre peut obtenir une mesure fiable du CMB (balayage de 14 ms par zone).
Corrigé (pour toi seulement) : 5τ = 5×1,5 ms = 7,5 ms < 14 ms : la température se stabilise pendant le balayage, la mesure est fiable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 5τ = 7,5 ms.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 14 ms.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mesure fiable.
    → à la place, l'élève commet cette erreur : Conclut non fiable.

---
## Exercice : Physique et raccordements routiers
Contexte et données : Une clothoïde raccorde une ligne droite à un arc de cercle : l'accélération y augmente linéairement avec le temps jusqu'à une valeur maximale constante sur l'arc de cercle. Figure 2 : sur la portion rectiligne OP, l'accélération est nulle. Référentiel terrestre galiléen. Véhicule assimilé à un point M, vitesse de norme constante v = 15,0 m/s. Programme Python : lignes 11 et 12, vx.append((x[i+1]-x[i])/dt) et vy.append((y[i+1]-y[i])/dt). Tableau (t en s ; a en m/s²) : 1,50 → 0,1587 ; 3,00 → 0,3218 ; 4,50 → 0,4824 ; 6,00 → 0,6411 ; 7,50 → 0,8070 ; 9,00 → 0,9506. Arc de cercle de centre C et de rayon r = 75,0 m. Forces : poids P, réaction R de la chaussée, frottement f (dans le plan vertical perpendiculaire à la route) ; cinq schémas proposés, seul le schéma 5 montre P et R qui se compensent et f dirigée vers C. Véhicule de 1 200 kg : f maximale de 10 400 N sur chaussée sèche et de 7 200 N sur chaussée humide. Plusieurs panneaux de limitation de vitesse sont proposés.

### Fiche `physique-et-raccordement-routier__Q1__000`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q1__001`
Question Q1 (0,5 pt) : Déterminer l'accélération sur la portion OP (figure 2) et caractériser le mouvement.
Corrigé (pour toi seulement) : a = 0 sur OP (ligne droite) : vitesse constante, mouvement rectiligne uniforme.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mouvement rectiligne uniforme.

### Fiche `physique-et-raccordement-routier__Q2__000`
Question Q2 (0,5 pt) : Écrire les lignes de programme calculant les coordonnées ax et ay de l'accélération.
Corrigé (pour toi seulement) : ax.append((vx[i+1]-vx[i])/dt) et ay.append((vy[i+1]-vy[i])/dt)
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée discrète de vx : (vx[i+1] − vx[i])/dt.
    → à la place, l'élève commet cette erreur : Utilise x au lieu de vx.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idem pour vy, avec une syntaxe cohérente avec le programme.

### Fiche `physique-et-raccordement-routier__Q3__000`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : rapport a/t, ou tracé de a(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q3__001`
Question Q3 (0,75 pt) : Vérifier, à l'aide du tableau, que l'accélération augmente linéairement avec le temps. Justifier la méthode.
Corrigé (pour toi seulement) : Le rapport a/t est quasi constant (≈ 0,106 à 0,108 m/s³) : a est proportionnelle à t, donc l'augmentation est linéaire (graphe a(t) : droite passant par l'origine).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode : rapport a/t, ou tracé de a(t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : a/t ≈ 0,107 pour toutes les valeurs.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité, donc augmentation linéaire.

### Fiche `physique-et-raccordement-routier__Q5__000`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression générale de a dans Frenet.
    → à la place, l'élève commet cette erreur : Inverse les composantes normale et tangentielle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v constante ⇒ dv/dt = 0.
    → à la place, l'élève commet cette erreur : Affirme sans justifier.

### Fiche `physique-et-raccordement-routier__Q5__001`
Question Q5 (0,5 pt) : Justifier que l'accélération entre S et Q s'écrit a = (v²/r)·uN.
Corrigé (pour toi seulement) : Dans le repère de Frenet, a = (v²/r)·uN + (dv/dt)·uT ; mouvement uniforme ⇒ dv/dt = 0 ⇒ a = (v²/r)·uN.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression générale de a dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v constante ⇒ dv/dt = 0.

### Fiche `physique-et-raccordement-routier__Q7__000`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P et R se compensent, donc f = m·a dirigée vers C.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q7__001`
Question Q7 (0,75 pt) : Indiquer, en justifiant, le numéro du schéma représentant correctement P, R et f, en s'appuyant sur l'accélération.
Corrigé (pour toi seulement) : 2e loi de Newton : P + R + f = m·a ; P et R se compensent donc f = m·a : f colinéaire à a, dirigée vers le centre C. Seul le schéma 5 convient.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton : somme des forces = m·a.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P et R se compensent, donc f = m·a dirigée vers C.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Schéma 5.

### Fiche `physique-et-raccordement-routier__Q8__000`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition m·v²/r ≤ fmax.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vmax = √(r·fmax/m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
    → à la place, l'élève commet cette erreur : Oublie la conversion m/s → km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).
    → à la place, l'élève commet cette erreur : Choisit d'après la chaussée sèche (90 km/h).

### Fiche `physique-et-raccordement-routier__Q8__001`
Question Q8 (1 pt) : Choisir le panneau de limitation de vitesse à placer avant le point O. Expliquer. (Résolution de problème.)
Corrigé (pour toi seulement) : f = m·v²/r ≤ fmax ⇒ v ≤ √(r·fmax/m). Chaussée sèche : √(75×10 400/1 200) ≈ 25,5 m/s ≈ 92 km/h ; chaussée humide : √(75×7 200/1 200) ≈ 21,2 m/s ≈ 76 km/h. Il faut couvrir le cas humide : panneau de limitation inférieure à 76 km/h (70 km/h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition m·v²/r ≤ fmax.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax = √(r·fmax/m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vmax ≈ 76 km/h (humide) et ≈ 92 km/h (sèche), conversion en km/h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix d'une limitation inférieure à 76 km/h (cas le plus défavorable).

---
## Exercice : Phytoremédiation
Contexte et données : Dépollution d'un sol viticole contenant du cuivre. M(Cu) = 63,5 g/mol ; teneur limite pour l'agriculture biologique mt = 150 mg/kg de terre ; masse de cuivre extraite par cycle de culture me = 90 mg/kg. Protocole : 1 kg de terre dans 1 L d'eau, filtration, solution S0 (1 L). V1 = 50,0 mL de S0 + iodure de potassium en excès : 2Cu2+ + 4I− → 2CuI(s) + I2. Le diiode est titré par le thiosulfate c2 = 2,0×10^−2 mol/L : I2 + 2S2O3^2− → 2I− + S4O6^2− ; VE = 15,0 mL.

### Fiche `phytoremediation__Q1__000`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs introduits dans les proportions stœchiométriques.
    → à la place, l'élève commet cette erreur : « Quand la solution change de couleur ».

### Fiche `phytoremediation__Q1__001`
Question Q1 (0,5 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Mélange stœchiométrique des réactifs titrant et titré (changement de réactif limitant).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs introduits dans les proportions stœchiométriques.

### Fiche `phytoremediation__Q2__000`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
    → à la place, l'élève commet cette erreur : Demi-équations non équilibrées en charges.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I2 oxydant (capte des électrons).
    → à la place, l'élève commet cette erreur : Inverse oxydant et réducteur.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q2__001`
Question Q2 (0,75 pt) : Déterminer, en justifiant, l'oxydant et le réducteur du titrage de I2 par S2O3^2−.
Corrigé (pour toi seulement) : I2 + 2e− = 2I− : I2 capte des électrons, c'est l'oxydant. 2S2O3^2− = S4O6^2− + 2e− : S2O3^2− cède des électrons, c'est le réducteur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équations des couples I2/I− et S4O6^2−/S2O3^2−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I2 oxydant (capte des électrons).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : S2O3^2− réducteur (cède des électrons).

### Fiche `phytoremediation__Q3__000`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(I2) = n(S2O3^2−)/2.

### Fiche `phytoremediation__Q3__001`
Question Q3 (0,5 pt) : Donner la relation, à l'équivalence, entre n1(I2) et nE(S2O3^2−).
Corrigé (pour toi seulement) : n1(I2) = nE(S2O3^2−)/2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : n(I2) = n(S2O3^2−)/2.

### Fiche `phytoremediation__Q4__000`
Question Q4 (0,75 pt) : Écrire la relation entre n1(I2) formé et n0(Cu2+) présents dans V1.
Corrigé (pour toi seulement) : 2 Cu2+ donnent 1 I2 (I− en excès) : n0(Cu2+) = 2·n1(I2).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cu2+ limitant (I− en excès).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients 2 et 1.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n0(Cu2+) = 2·n1(I2).

### Fiche `phytoremediation__Q5__000`
Question Q5 (0,5 pt) : En déduire que n0(Cu2+) = 3,0×10^−4 mol.
Corrigé (pour toi seulement) : n0 = 2·n1 = 2×nE/2 = c2·VE = 2,0×10^−2×15,0×10^−3 = 3,0×10^−4 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison : n0 = c2·VE.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,0×10^−4 mol (VE en L).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `phytoremediation__Q5__001`
Question Q5 (0,5 pt) : En déduire que n0(Cu2+) = 3,0×10^−4 mol.
Corrigé (pour toi seulement) : n0 = 2·n1 = 2×nE/2 = c2·VE = 2,0×10^−2×15,0×10^−3 = 3,0×10^−4 mol.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison : n0 = c2·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,0×10^−4 mol (VE en L).

### Fiche `phytoremediation__Q6__000`
Question Q6 (0,75 pt) : Calculer la masse de cuivre présente dans 1 kg de terre.
Corrigé (pour toi seulement) : S0 (1 L) = 20×V1 : m = 20×3,0×10^−4×63,5 ≈ 0,38 g (381 mg).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 20 (1 L / 50 mL).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = n·M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 0,38 g.

### Fiche `phytoremediation__Q7__000`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Divise 381 par 90 sans retirer 150 (≈ 4,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mêmes unités (mg/kg).
    → à la place, l'élève commet cette erreur : Mélange g et mg.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : N ≈ 2,6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Arrondi à l'entier supérieur.
    → à la place, l'élève commet cette erreur : Arrondit à 2.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nmin = 3.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `phytoremediation__Q7__001`
Question Q7 (1,25 pt) : Déterminer le nombre minimal de cycles de culture pour atteindre la teneur limite. (Résolution de problème.)
Corrigé (pour toi seulement) : Il faut retirer 381 − 150 = 231 mg/kg ; N = 231/90 ≈ 2,6 ; nombre entier : Nmin = 3 cycles.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse à extraire = masse présente − 150 mg.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mêmes unités (mg/kg).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 2,6.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Arrondi à l'entier supérieur.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Nmin = 3.

---
## Exercice : Points de règlement au tennis de table
Contexte et données : Balle de 2,7 g, diamètre 40 mm ; g = 9,81 N/kg. Article 2.6.2 : la balle lancée verticalement doit s'élever d'au moins 16 cm. Article 2.1.3 : lâchée de 30 cm, la balle doit rebondir d'environ 23 cm. Balle ponctuelle M, frottements négligés, référentiel terrestre galiléen, axes Ox horizontal et Oy vertical vers le haut. Figure 2 : la chronophotographie du lancer montre un mouvement vertical vers le haut. Figure 3 : v(t) est une droite décroissante passant par A(0 ms ; 3,2 m/s) et B(300 ms ; 0,2 m/s). À t = 0, M est en O avec la vitesse v0. Programme python 1, ligne 6 : v_0 = np.sqrt(2*g*h_max) ; python 2, ligne 8 à compléter : v_ini = … (en km/h). Figure 6 (chute depuis 30 cm puis rebond à t = 0,24 s) : pendant la chute, les ronds (⚫) croissent depuis 0, les triangles (▲) décroissent et les carrés (■) restent constants. Après le rebond : t = 0,27 s : Ec = 5,4 mJ, Epp = 1,3 mJ ; t = 0,29 s : Ec = 4,5 mJ, Epp = 2,2 mJ ; t = 0,32 s : Ec = Epp = 3,4 mJ. Cinémomètre Doppler placé face au joueur : f0 = 24,125 GHz ; |Δf| = 2·f0·v/c ; mesure |Δf| = 4 470 Hz ; record du monde du smash : 112,5 km/h.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__000`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.

### Fiche `points-de-reglement-au-tennis-de-table__Q10__001`
Question Q10 (0,5 pt) : Calculer la valeur minimale de v0 affichée.
Corrigé (pour toi seulement) : v0 = √(2×9,81×0,16) ≈ 1,8 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,8.
    → à la place, l'élève commet cette erreur : Avec h = 16 : 17,7 m/s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m/s.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__000`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Multiplication par 3,6.
    → à la place, l'élève commet cette erreur : Divise par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q11__001`
Question Q11 (0,5 pt) : Compléter la ligne 8 du programme pour obtenir la vitesse en km/h.
Corrigé (pour toi seulement) : v_ini = 3.6*v_0
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Multiplication par 3,6.

### Fiche `points-de-reglement-au-tennis-de-table__Q12__001`
Question Q12 (0,75 pt) : Associer, pendant la chute (0 à 0,24 s), les symboles ⚫, ▲ et ■ aux énergies cinétique, potentielle et mécanique, en justifiant.
Corrigé (pour toi seulement) : La vitesse augmente : Ec augmente depuis 0 (⚫). L'altitude diminue : Epp diminue (▲). Em = Ec + Epp constante (■).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ⚫ = Ec (vitesse croissante depuis 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ▲ = Epp (altitude décroissante).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ■ = Em (constante).

### Fiche `points-de-reglement-au-tennis-de-table__Q13__000`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relevé de plusieurs couples (Ec, Epp).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conservation vérifiée.

### Fiche `points-de-reglement-au-tennis-de-table__Q13__001`
Question Q13 (0,75 pt) : Vérifier, avec quelques valeurs de la figure 6, que l'énergie mécanique se conserve après le rebond et vaut environ 6,7 mJ.
Corrigé (pour toi seulement) : t = 0,27 s : 5,4 + 1,3 = 6,7 mJ ; t = 0,29 s : 4,5 + 2,2 = 6,7 mJ ; t = 0,32 s : 3,4 + 3,4 = 6,8 mJ : Em ≈ constante ≈ 6,7 mJ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relevé de plusieurs couples (Ec, Epp).
    → à la place, l'élève commet cette erreur : Un seul point utilisé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Em = Ec + Epp ≈ 6,7 mJ à chaque date.
    → à la place, l'élève commet cette erreur : Calcule Ec − Epp.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation vérifiée.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__000`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au sommet, Ec = 0 et Em = Epp.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : h' = Em/(m·g).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 23 cm du règlement.
    → à la place, l'élève commet cette erreur : Pas de comparaison.

### Fiche `points-de-reglement-au-tennis-de-table__Q14__001`
Question Q14 (1 pt) : Déterminer la hauteur du rebond. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Au sommet, Ec = 0 : Em = m·g·h' ⇒ h' = 6,7×10^−3/(2,7×10^−3×9,81) ≈ 0,25 m = 25 cm, proche des 23 cm du règlement (les frottements réduisent un peu la hauteur).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Au sommet, Ec = 0 et Em = Epp.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' = Em/(m·g).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : h' ≈ 25 cm (masse en kg, mJ en J).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 23 cm du règlement.

### Fiche `points-de-reglement-au-tennis-de-table__Q15__000`
Question Q15 (0,5 pt) : Expliquer pourquoi la situation illustre l'effet Doppler.
Corrigé (pour toi seulement) : L'onde émise est réfléchie par la balle en mouvement par rapport au récepteur : la fréquence reçue diffère de la fréquence émise.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réflexion sur un objet en mouvement.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue différente de la fréquence émise.

### Fiche `points-de-reglement-au-tennis-de-table__Q15__001`
Question Q15 (0,5 pt) : Expliquer pourquoi la situation illustre l'effet Doppler.
Corrigé (pour toi seulement) : L'onde émise est réfléchie par la balle en mouvement par rapport au récepteur : la fréquence reçue diffère de la fréquence émise.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réflexion sur un objet en mouvement.
    → à la place, l'élève commet cette erreur : Dit que c'est le cinémomètre qui bouge.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fréquence reçue différente de la fréquence émise.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `points-de-reglement-au-tennis-de-table__Q16__000`
Question Q16 (0,5 pt) : Déterminer le signe du décalage Doppler quand la balle s'approche du cinémomètre.
Corrigé (pour toi seulement) : À l'approche, fR > f0 : Δf = fR − f0 > 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Fréquence reçue plus grande à l'approche.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δf > 0 (avec la convention fR − f0).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `points-de-reglement-au-tennis-de-table__Q16__001`
Question Q16 (0,5 pt) : Déterminer le signe du décalage Doppler quand la balle s'approche du cinémomètre.
Corrigé (pour toi seulement) : À l'approche, fR > f0 : Δf = fR − f0 > 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Fréquence reçue plus grande à l'approche.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δf > 0 (avec la convention fR − f0).
    → à la place, l'élève commet cette erreur : Δf < 0.

### Fiche `points-de-reglement-au-tennis-de-table__Q17__000`
Question Q17 (0,5 pt) : Calculer la vitesse de ce smash (|Δf| = 4 470 Hz).
Corrigé (pour toi seulement) : v = |Δf|·c/(2f0) = 4 470×3,00×10^8/(2×24,125×10^9) ≈ 27,8 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = Δf·c/(2f0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 27,8 m/s.
    → à la place, l'élève commet cette erreur : GHz non convertis.

### Fiche `points-de-reglement-au-tennis-de-table__Q17__001`
Question Q17 (0,5 pt) : Calculer la vitesse de ce smash (|Δf| = 4 470 Hz).
Corrigé (pour toi seulement) : v = |Δf|·c/(2f0) = 4 470×3,00×10^8/(2×24,125×10^9) ≈ 27,8 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = Δf·c/(2f0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 27,8 m/s.
