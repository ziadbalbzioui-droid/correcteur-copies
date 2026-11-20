# Lot 091 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_091.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le cyclotron Arronax
Contexte et données : Cyclotron : ions H− accélérés entre deux plaques (zone accélératrice), émis en O sans vitesse initiale, axe Ox orienté dans le sens du mouvement. Données : m = 1,67×10^−27 kg ; q = −e = −1,6×10^−19 C ; d = 5,0 mm ; U = 65 kV ; E = U/d ; 1 eV = 1,60×10^−19 J ; g = 9,81 N/kg. À chaque passage entre les plaques, gain d'énergie cinétique 1,0×10^−14 J ; deux passages par tour ; énergie cinétique de sortie 70 MeV. Partie 2 : O (Z = 8), F (Z = 9) ; E = h·c/λ, h = 6,63×10^−34 J·s ; protons H(1,1) sur cible d'oxygène 18, avec production d'un neutron. Le fluor 18 se désintègre par radioactivité β+, photons d'énergie moyenne 511 keV ; domaine gamma pour λ < 10^−11 m environ. Examen : injection, 1 h d'attente, 30 min de clichés, sortie à 2 h. dN/dt = −λN ; t1/2 = ln2/λ. Lectures graphiques : t1/2 ≈ 6 500 s ; à t = 5 400 s, il reste 57 % des noyaux.

### Fiche `le-cyclotron-arronax__Q15__008`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N/N0 < 0,01.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = −ln(0,01)/λ.
    → à la place, l'élève commet cette erreur : t = ln(0,01)/λ (durée négative).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la courte durée / faible exposition.

### Fiche `le-cyclotron-arronax__Q15__009`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Raisonnement en demi-vies : 2^−7 ≈ 0,8 % ⇒ environ 7 t1/2 ≈ 12,6 h.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N/N0 < 0,01.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,01)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la courte durée / faible exposition.

### Fiche `le-cyclotron-arronax__Q15__010`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N/N0 < 0,01.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,01)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la courte durée / faible exposition.

### Fiche `le-cyclotron-arronax__Q15__011`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N/N0 < 0,01.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,01)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la courte durée / faible exposition.

### Fiche `le-cyclotron-arronax__Q15__012`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N/N0 < 0,01.
    → à la place, l'élève commet cette erreur : Utilise 1 au lieu de 0,01.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = −ln(0,01)/λ.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur la courte durée / faible exposition.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `le-cyclotron-arronax__Q15__013`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N/N0 < 0,01.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = −ln(0,01)/λ.
    → à la place, l'élève commet cette erreur : t = ln(0,01)/λ (durée négative).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 4,3×10^4 s ≈ 12 h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la courte durée / faible exposition.

### Fiche `le-cyclotron-arronax__Q15__014`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N/N0 < 0,01.
    → à la place, l'élève commet cette erreur : Utilise 1 au lieu de 0,01.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,01)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur la courte durée / faible exposition.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `le-cyclotron-arronax__Q15__015`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition N/N0 < 0,01.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = −ln(0,01)/λ.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la courte durée / faible exposition.

### Fiche `le-cyclotron-arronax__Q15__016`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N/N0 < 0,01.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,01)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la courte durée / faible exposition.

### Fiche `le-cyclotron-arronax__Q15__017`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N/N0 < 0,01.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = −ln(0,01)/λ.
    → à la place, l'élève commet cette erreur : t = ln(0,01)/λ (durée négative).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 4,3×10^4 s ≈ 12 h.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur la courte durée / faible exposition.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `le-cyclotron-arronax__Q1__002`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Écrit Fe = e·U·d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
    → à la place, l'élève commet cette erreur : Oublie de convertir d en m et U en V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : poids négligeable.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-cyclotron-arronax__Q1__003`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = m·g et Fe = e·U/d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : poids négligeable.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-cyclotron-arronax__Q1__004`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = m·g et Fe = e·U/d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
    → à la place, l'élève commet cette erreur : Oublie de convertir d en m et U en V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : poids négligeable.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-cyclotron-arronax__Q1__005`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = m·g et Fe = e·U/d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : poids négligeable.

### Fiche `le-cyclotron-arronax__Q1__006`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Écrit Fe = e·U·d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : poids négligeable.

### Fiche `le-cyclotron-arronax__Q1__007`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : poids négligeable.

### Fiche `le-cyclotron-arronax__Q1__008`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
    → à la place, l'élève commet cette erreur : Oublie de convertir d en m et U en V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : poids négligeable.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-cyclotron-arronax__Q1__009`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Écrit Fe = e·U·d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : poids négligeable.

### Fiche `le-cyclotron-arronax__Q1__010`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = m·g et Fe = e·U/d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : poids négligeable.

### Fiche `le-cyclotron-arronax__Q1__011`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = m·g et Fe = e·U/d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : poids négligeable.

### Fiche `le-cyclotron-arronax__Q1__012`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = m·g et Fe = e·U/d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : poids négligeable.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-cyclotron-arronax__Q1__013`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = m·g et Fe = e·U/d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : poids négligeable.

### Fiche `le-cyclotron-arronax__Q1__014`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Écrit Fe = e·U·d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : poids négligeable.

### Fiche `le-cyclotron-arronax__Q1__015`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Écrit Fe = e·U·d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
    → à la place, l'élève commet cette erreur : Oublie de convertir d en m et U en V.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : poids négligeable.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-cyclotron-arronax__Q1__016`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = m·g et Fe = e·U/d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conclusion : poids négligeable.

### Fiche `le-cyclotron-arronax__Q1__017`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Écrit Fe = e·U·d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : poids négligeable.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-cyclotron-arronax__Q3__002`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Obtient ax = −e·U/(m·d) (signes mal gérés).

### Fiche `le-cyclotron-arronax__Q3__003`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
    → à la place, l'élève commet cette erreur : Inclut le poids dans le bilan sans le négliger.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Obtient ax = −e·U/(m·d) (signes mal gérés).

### Fiche `le-cyclotron-arronax__Q3__004`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
    → à la place, l'élève commet cette erreur : Inclut le poids dans le bilan sans le négliger.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `le-cyclotron-arronax__Q3__005`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
    → à la place, l'élève commet cette erreur : Inclut le poids dans le bilan sans le négliger.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Obtient ax = −e·U/(m·d) (signes mal gérés).

### Fiche `le-cyclotron-arronax__Q3__006`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
    → à la place, l'élève commet cette erreur : Inclut le poids dans le bilan sans le négliger.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Obtient ax = −e·U/(m·d) (signes mal gérés).

### Fiche `le-cyclotron-arronax__Q3__007`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = e·U/(m·d) (signe positif).

### Fiche `le-cyclotron-arronax__Q3__008`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-cyclotron-arronax__Q3__009`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).

### Fiche `le-cyclotron-arronax__Q3__010`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).

### Fiche `le-cyclotron-arronax__Q3__011`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = e·U/(m·d) (signe positif).

### Fiche `le-cyclotron-arronax__Q3__012`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Obtient ax = −e·U/(m·d) (signes mal gérés).

### Fiche `le-cyclotron-arronax__Q3__013`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = e·U/(m·d) (signe positif).

### Fiche `le-cyclotron-arronax__Q3__014`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = e·U/(m·d) (signe positif).

### Fiche `le-cyclotron-arronax__Q3__015`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ax = e·U/(m·d) (signe positif).

### Fiche `le-cyclotron-arronax__Q3__016`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
    → à la place, l'élève commet cette erreur : Inclut le poids dans le bilan sans le négliger.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-cyclotron-arronax__Q3__017`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Système, référentiel, 2e loi de Newton avec Fe seule.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Obtient ax = −e·U/(m·d) (signes mal gérés).

### Fiche `le-cyclotron-arronax__Q4__002`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale vx(0) = 0.
    → à la place, l'élève commet cette erreur : Ignore les constantes d'intégration.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q4__003`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de ax.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale x(0) = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `le-cyclotron-arronax__Q4__004`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx.
    → à la place, l'élève commet cette erreur : Oublie le facteur ½.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q4__005`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de ax.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale vx(0) = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx.
    → à la place, l'élève commet cette erreur : Oublie le facteur ½.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q4__006`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.

### Fiche `le-cyclotron-arronax__Q4__007`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale vx(0) = 0.
    → à la place, l'élève commet cette erreur : Ignore les constantes d'intégration.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx.
    → à la place, l'élève commet cette erreur : Oublie le facteur ½.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale x(0) = 0.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `le-cyclotron-arronax__Q4__008`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de ax.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale vx(0) = 0.
    → à la place, l'élève commet cette erreur : Ignore les constantes d'intégration.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale x(0) = 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `le-cyclotron-arronax__Q4__009`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de ax.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de vx.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale x(0) = 0.
