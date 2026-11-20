# Lot 015 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_015.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Cargo dirigeable
Contexte et données : Dirigeable : V = 180 000 m³ ; masse avant remplissage md = 65 t. Données : MHe = 4,0 g/mol ; R = 8,314 J·K^−1·mol^−1 ; T(K) = θ(°C) + 273 ; 1,0 bar = 1,0×10^5 Pa ; g = 9,8 m/s². Rempli d'hélium (gaz parfait) à P = 1,1 bar et θ = 25 °C. Propositions pour la poussée d'Archimède : Pa = ρair·V·g ; Pa = mair·V·g ; Pa = −ρair·V·g (vecteurs). Lecture sur la figure 1 : ρair(3 000 m) ≈ 0,87 kg/m³ ; ρair diminue avec l'altitude. Partie 2 : réservoir d'eau, diamètre en A dA = 3,0 m, sortie en B dB = 15 cm, ρeau = 1 000 kg/m³, H = zA − zB = 30 m ; Bernoulli : P + ½ρv² + ρgz = constante ; Dv = v·S ; pressions en A et B égales à la pression atmosphérique. Charge : morceau de bois de 8 t.

### Fiche `cargo-dirigeable__Q5__016`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P + Pa = 0 (vecteurs).

### Fiche `cargo-dirigeable__Q5__017`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 1re loi de Newton citée (ou 2e avec a = 0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + Pa = 0 (vecteurs).

### Fiche `cargo-dirigeable__Q6__002`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Oublie la masse de l'hélium (≈ 92 t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mcharge = Pa/g − mHe − md.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `cargo-dirigeable__Q6__003`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mcharge = Pa/g − mHe − md.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 60 t.

### Fiche `cargo-dirigeable__Q6__004`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Oublie la masse de l'hélium (≈ 92 t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mcharge = Pa/g − mHe − md.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `cargo-dirigeable__Q6__005`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mcharge = Pa/g − mHe − md.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 60 t.

### Fiche `cargo-dirigeable__Q6__006`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mcharge = Pa/g − mHe − md.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 60 t.

### Fiche `cargo-dirigeable__Q6__007`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Oublie la masse de l'hélium (≈ 92 t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mcharge = Pa/g − mHe − md.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 60 t.

### Fiche `cargo-dirigeable__Q6__008`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Oublie la masse de l'hélium (≈ 92 t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mcharge = Pa/g − mHe − md.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `cargo-dirigeable__Q6__009`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mcharge = Pa/g − mHe − md.
    → à la place, l'élève commet cette erreur : Oublie de diviser Pa par g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `cargo-dirigeable__Q6__010`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Oublie la masse de l'hélium (≈ 92 t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mcharge = Pa/g − mHe − md.
    → à la place, l'élève commet cette erreur : Oublie de diviser Pa par g.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 60 t.

### Fiche `cargo-dirigeable__Q6__011`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Oublie la masse de l'hélium (≈ 92 t).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mcharge = Pa/g − mHe − md.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `cargo-dirigeable__Q6__012`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Oublie la masse de l'hélium (≈ 92 t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mcharge = Pa/g − mHe − md.
    → à la place, l'élève commet cette erreur : Oublie de diviser Pa par g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `cargo-dirigeable__Q6__013`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mcharge = Pa/g − mHe − md.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `cargo-dirigeable__Q6__014`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mcharge = Pa/g − mHe − md.
    → à la place, l'élève commet cette erreur : Oublie de diviser Pa par g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `cargo-dirigeable__Q6__015`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mcharge = Pa/g − mHe − md.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `cargo-dirigeable__Q6__016`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Oublie la masse de l'hélium (≈ 92 t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mcharge = Pa/g − mHe − md.
    → à la place, l'élève commet cette erreur : Oublie de diviser Pa par g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `cargo-dirigeable__Q6__017`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mcharge = Pa/g − mHe − md.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 60 t.

### Fiche `cargo-dirigeable__Q7__002`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA/vB = SB/SA = (dB/dA)².
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport ≈ 2,5×10^−3, d'où la conclusion.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `cargo-dirigeable__Q7__003`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA/vB = SB/SA = (dB/dA)².
    → à la place, l'élève commet cette erreur : Rapport des diamètres non élevé au carré (0,05).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport ≈ 2,5×10^−3, d'où la conclusion.

### Fiche `cargo-dirigeable__Q7__004`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA/vB = SB/SA = (dB/dA)².
    → à la place, l'élève commet cette erreur : Rapport des diamètres non élevé au carré (0,05).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport ≈ 2,5×10^−3, d'où la conclusion.
    → à la place, l'élève commet cette erreur : Conclut sans calculer le rapport.

### Fiche `cargo-dirigeable__Q7__005`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA/vB = SB/SA = (dB/dA)².
    → à la place, l'élève commet cette erreur : Rapport des diamètres non élevé au carré (0,05).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport ≈ 2,5×10^−3, d'où la conclusion.
    → à la place, l'élève commet cette erreur : Conclut sans calculer le rapport.

### Fiche `cargo-dirigeable__Q7__006`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport ≈ 2,5×10^−3, d'où la conclusion.

### Fiche `cargo-dirigeable__Q7__007`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport ≈ 2,5×10^−3, d'où la conclusion.

### Fiche `cargo-dirigeable__Q7__008`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport ≈ 2,5×10^−3, d'où la conclusion.

### Fiche `cargo-dirigeable__Q7__009`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA/vB = SB/SA = (dB/dA)².
    → à la place, l'élève commet cette erreur : Rapport des diamètres non élevé au carré (0,05).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport ≈ 2,5×10^−3, d'où la conclusion.

### Fiche `cargo-dirigeable__Q7__010`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport ≈ 2,5×10^−3, d'où la conclusion.

### Fiche `cargo-dirigeable__Q7__011`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport ≈ 2,5×10^−3, d'où la conclusion.
    → à la place, l'élève commet cette erreur : Conclut sans calculer le rapport.

### Fiche `cargo-dirigeable__Q7__012`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport ≈ 2,5×10^−3, d'où la conclusion.
    → à la place, l'élève commet cette erreur : Conclut sans calculer le rapport.

### Fiche `cargo-dirigeable__Q7__013`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport ≈ 2,5×10^−3, d'où la conclusion.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `cargo-dirigeable__Q7__014`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA/vB = SB/SA = (dB/dA)².
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport ≈ 2,5×10^−3, d'où la conclusion.

### Fiche `cargo-dirigeable__Q7__015`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport ≈ 2,5×10^−3, d'où la conclusion.
    → à la place, l'élève commet cette erreur : Conclut sans calculer le rapport.

### Fiche `cargo-dirigeable__Q7__016`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport ≈ 2,5×10^−3, d'où la conclusion.

### Fiche `cargo-dirigeable__Q7__017`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport ≈ 2,5×10^−3, d'où la conclusion.

### Fiche `cargo-dirigeable__Q8__002`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
    → à la place, l'élève commet cette erreur : Oublie de justifier la suppression du terme vA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB = √(2gH) avec zA − zB = H.
    → à la place, l'élève commet cette erreur : Erreur de signe sur zA − zB.

### Fiche `cargo-dirigeable__Q8__003`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__004`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__005`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__006`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
    → à la place, l'élève commet cette erreur : Oublie de justifier la suppression du terme vA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__007`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB = √(2gH) avec zA − zB = H.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `cargo-dirigeable__Q8__008`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
    → à la place, l'élève commet cette erreur : Oublie de justifier la suppression du terme vA.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB = √(2gH) avec zA − zB = H.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `cargo-dirigeable__Q8__009`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__010`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__011`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__012`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
    → à la place, l'élève commet cette erreur : Oublie de justifier la suppression du terme vA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__013`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__014`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
    → à la place, l'élève commet cette erreur : Oublie de justifier la suppression du terme vA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__015`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
    → à la place, l'élève commet cette erreur : Oublie de justifier la suppression du terme vA.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__016`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__017`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.
