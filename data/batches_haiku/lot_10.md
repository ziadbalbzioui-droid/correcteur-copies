# Lot 10 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_10.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `le-cyclotron-arronax__Q13__001`
Question Q13 (0,5 pt) : Calculer la constante radioactive λ du fluor 18.
Corrigé (pour toi seulement) : λ = ln2/t1/2 = ln2/6 500 ≈ 1,07×10^−4 s^−1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ ≈ 1,1×10^−4.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s^−1.

### Fiche `le-cyclotron-arronax__Q14__000`
Question Q14 (0,5 pt) : Déterminer le pourcentage de traceur restant après l'analyse des clichés.
Corrigé (pour toi seulement) : Durée écoulée : 1 h + 30 min = 5 400 s. Lecture : ≈ 57 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de 1 h 30 = 5 400 s.
    → à la place, l'élève commet cette erreur : Prend 2 h (sortie du patient).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 % (lecture ou calcul e^(−λt)).

### Fiche `le-cyclotron-arronax__Q14__001`
Question Q14 (0,5 pt) : Déterminer le pourcentage de traceur restant après l'analyse des clichés.
Corrigé (pour toi seulement) : Durée écoulée : 1 h + 30 min = 5 400 s. Lecture : ≈ 57 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée de 1 h 30 = 5 400 s.
    → à la place, l'élève commet cette erreur : Prend seulement 30 min.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 57 % (lecture ou calcul e^(−λt)).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `le-cyclotron-arronax__Q15__000`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N/N0 < 0,01.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,01)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur la courte durée / faible exposition.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `le-cyclotron-arronax__Q15__001`
Question Q15 (1 pt) : Calculer la durée pour qu'il reste moins de 1 % de traceur. Commenter.
Corrigé (pour toi seulement) : e^(−λt) < 0,01 ⇒ t > −ln(0,01)/λ = ln(100)×6 500/ln2 ≈ 4,3×10^4 s ≈ 12 h. Durée courte : le traceur ne reste qu'une demi-journée, risque d'irradiation limité.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N/N0 < 0,01.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = −ln(0,01)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 4,3×10^4 s ≈ 12 h.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur la courte durée / faible exposition.

### Fiche `le-cyclotron-arronax__Q1__000`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : poids négligeable.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-cyclotron-arronax__Q1__001`
Question Q1 (0,75 pt) : Montrer que le poids de l'ion H− est négligeable devant la force électrique.
Corrigé (pour toi seulement) : P = m·g ; Fe = e·E = e·U/d. Fe/P = e·U/(d·m·g) = 1,6×10^−19×65×10^3/(5,0×10^−3×1,67×10^−27×9,81) ≈ 1,3×10^14 : poids négligeable.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = m·g et Fe = e·U/d.
    → à la place, l'élève commet cette erreur : Écrit Fe = e·U·d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rapport Fe/P ≈ 10^14 (conversions kV et mm).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : poids négligeable.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-cyclotron-arronax__Q3__000`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m·a = q·E avec q = −e et E orienté selon −i.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-cyclotron-arronax__Q3__001`
Question Q3 (0,75 pt) : Exprimer l'accélération ax de l'ion en fonction de e, U, d et m avec la deuxième loi de Newton.
Corrigé (pour toi seulement) : Système {ion H−}, référentiel galiléen, poids négligé : m·a = q·E = −e·E. E = −(U/d)·i donc a = (e·U/(m·d))·i ; ax = e·U/(m·d).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Système, référentiel, 2e loi de Newton avec Fe seule.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m·a = q·E avec q = −e et E orienté selon −i.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ax = e·U/(m·d) (signe positif).
    → à la place, l'élève commet cette erreur : Obtient ax = −e·U/(m·d) (signes mal gérés).

### Fiche `le-cyclotron-arronax__Q4__000`
Question Q4 (1 pt) : Montrer que vx(t) = (e·U/(m·d))·t et x(t) = ½·(e·U/(m·d))·t².
Corrigé (pour toi seulement) : Primitive de ax : vx = (eU/md)·t + C1, vx(0) = 0 ⇒ C1 = 0. Primitive de vx : x = ½(eU/md)·t² + C2, x(0) = 0 ⇒ C2 = 0.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Primitivation de ax.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition initiale vx(0) = 0.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Primitivation de vx.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition initiale x(0) = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `le-cyclotron-arronax__Q5__000`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Détermination de tS tel que x(tS) = d.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie = √(2eU/m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q5__001`
Question Q5 (0,75 pt) : Calculer la vitesse vsortie de l'ion après le premier passage (x = d).
Corrigé (pour toi seulement) : x(tS) = d ⇒ tS = d·√(2m/(eU)). vsortie = (eU/md)·tS = √(2eU/m) = √(2×1,60×10^−19×65×10^3/1,67×10^−27) ≈ 3,5×10^6 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Détermination de tS tel que x(tS) = d.
    → à la place, l'élève commet cette erreur : Prend tS = d/v sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vsortie = √(2eU/m).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vsortie ≈ 3,5×10^6 m/s.

### Fiche `le-cyclotron-arronax__Q6__001`
Question Q6 (0,5 pt) : Vérifier que l'énergie cinétique à la sortie vaut Ec = 1,0×10^−14 J.
Corrigé (pour toi seulement) : Ec = ½·m·v² = ½×1,67×10^−27×(3,53×10^6)² ≈ 1,04×10^−14 J ≈ 1,0×10^−14 J.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ec = ½·m·v².
    → à la place, l'élève commet cette erreur : Ec = m·v² (oubli du ½).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur ≈ 1,0×10^−14 J.

### Fiche `le-cyclotron-arronax__Q7__000`
Question Q7 (1 pt) : Calculer le nombre de tours complets effectués avant la sortie (70 MeV en sortie, 1,0×10^−14 J par passage). (Résolution de problème.)
Corrigé (pour toi seulement) : Ec,S = 70×10^6×1,60×10^−19 = 1,12×10^−11 J. Nombre de passages = 1,12×10^−11/1,0×10^−14 = 1 120. Deux passages par tour : N = 560 tours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion 70 MeV → J.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Nombre de passages = Ec,S / Ec par passage.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Deux passages par tour.
    → à la place, l'élève commet cette erreur : Oublie les deux passages par tour (1 120 tours).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N = 560 tours.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-cyclotron-arronax__Q8__000`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réactifs et produits corrects.
    → à la place, l'élève commet cette erreur : Oublie le neutron.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de A et Z vérifiée.
    → à la place, l'élève commet cette erreur : Écrit F(19,9).

### Fiche `le-cyclotron-arronax__Q8__001`
Question Q8 (0,5 pt) : Écrire l'équation de la réaction nucléaire conduisant à la formation du fluor 18 (protons sur oxygène 18, production d'un neutron).
Corrigé (pour toi seulement) : H(1,1) + O(18,8) → F(18,9) + n(1,0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs et produits corrects.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation de A et Z vérifiée.
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `le-cyclotron-arronax__Q9__000`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Noyau fils O(18,8).
    → à la place, l'élève commet cette erreur : Noyau fils Ne(18,10).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée (A et Z).
    → à la place, l'élève commet cette erreur : Équation non équilibrée (conservation de la charge ou de la masse non respectée).

### Fiche `le-cyclotron-arronax__Q9__001`
Question Q9 (0,75 pt) : Nom et symbole de la particule émise lors d'une désintégration β+ ; écrire l'équation de désintégration du fluor 18.
Corrigé (pour toi seulement) : Positon (positron) e(0,+1). F(18,9) → O(18,8) + e(0,1), par conservation de A et Z.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Positon, symbole e(0,+1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Noyau fils O(18,8).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée (A et Z).

---
## Exercice : Le gallate de propyle
Contexte et données : Synthèse du gallate de propyle (E310) à partir d'acide gallique et de propan-1-ol, en présence d'ions H+ (indiqués au-dessus de la flèche). Le groupe carboxyle de l'acide gallique devient un groupe ester. Mécanisme en 5 étapes : l'espèce A, formée à l'étape 4, est consommée à une étape suivante. Teneur maximale autorisée : 200 mg par kg d'aliment. M(acide gallique) = 170,1 g/mol ; M(gallate de propyle) = 212,2 g/mol ; ρ(huile d'olive) = 0,91 kg/L ; propan-1-ol en excès ; rendement 60 % ; stœchiométrie 1:1.

### Fiche `le-gallate-de-propyle__Q1__000`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `le-gallate-de-propyle__Q1__001`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques modifiés lors de la transformation et nommer les familles correspondantes.
Corrigé (pour toi seulement) : Le groupe carboxyle (famille des acides carboxyliques) de l'acide gallique devient un groupe ester (famille des esters) dans le gallate de propyle.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Carboxyle → acide carboxylique.
    → à la place, l'élève commet cette erreur : Cite les groupes hydroxyle du cycle (non modifiés).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `le-gallate-de-propyle__Q4__000`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.

### Fiche `le-gallate-de-propyle__Q4__001`
Question Q4 (0,5 pt) : Indiquer le rôle des ions H+ lors de la transformation.
Corrigé (pour toi seulement) : Catalyseur : absent du bilan (indiqué au-dessus de la flèche), il accélère la réaction.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Catalyseur.
    → à la place, l'élève commet cette erreur : Le présente comme un réactif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Justification : absent du bilan / accélère la réaction.
    → à la place, l'élève commet cette erreur : Dit qu'il augmente le rendement.

### Fiche `le-gallate-de-propyle__Q5__000`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmenter le rendement.
    → à la place, l'élève commet cette erreur : Dit que l'excès accélère la réaction (seule justification).

### Fiche `le-gallate-de-propyle__Q5__001`
Question Q5 (0,5 pt) : Indiquer l'intérêt d'introduire le propan-1-ol en excès.
Corrigé (pour toi seulement) : Déplacer l'équilibre pour augmenter le rendement (consommer davantage l'acide gallique).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter le rendement.

### Fiche `le-gallate-de-propyle__Q6__001`
Question Q6 (1 pt) : Déterminer la masse d'acide gallique nécessaire pour 500 L d'huile à la teneur maximale (rendement 60 %). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : m(huile) = 0,91×500 = 455 kg ; m(gallate) = 455×200 mg = 91 g ; n = 91/212,2 ≈ 0,43 mol ; avec 60 % : n(acide) = 0,43/0,60 ≈ 0,71 mol ; m = 0,71×170,1 ≈ 1,2×10^2 g : faible masse pour un grand volume d'huile.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m(huile) = 455 kg et m(gallate) = 91 g.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(gallate) ≈ 0,43 mol.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Prise en compte du rendement : division par 0,60.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m(acide gallique) ≈ 120 g, avec un commentaire.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

---
## Exercice : Le kéfir de fruit
Contexte et données : Titrage conductimétrique de V1 = 250,0 mL d'eau du robinet par le nitrate d'argent C = 1,00×10^−2 mol/L : Ag+ + Cl− → AgCl(s). M(Cl) = 35,5 g/mol ; λ(Cl−) = 7,6 ; λ(NO3−) = 7,1 ; λ(Ag+) = 6,2 mS·m²/mol. Programme Python : ligne 4 « V1 = … » (volume titré en mL), ligne 5 « C = … » (mol/L), ligne 7 « VE = … », lignes 11 et 13 déjà écrites sur le modèle [valeur pour V = 0, V = VE, V = Vmax] ; ligne 15 « nproduit = [ … ] » (AgCl formé), volumes en mL convertis par 0.001. Figure 2 : σ diminue légèrement puis augmente ; les deux droites se coupent à VE = 10,8 mL. Teneur maximale en chlorure pour la fermentation : 2 g/L. Fermentation : C6H12O6 → 2 CH3CH2OH + 2 CO2(g) ; M(glucose) = 180,0 g/mol ; VBoisson = 1 L ; 20 g de glucose introduits ; suivi de la concentration en éthanol. Figure 3 : ln Cglu en fonction de t, droite d'équation ln Cglu = −5,34×10^−6·t − 2,22 ; t1/2 = ln2/k. Recette : fermenter au moins 24 h. IR : O–H 3 200–3 700 cm^−1 (forte, large) ; C=O 1 650–1 730 (forte, fine) ; C=C 1 620–1 680. Spectre B : bande forte et large vers 3 200–3 400 cm^−1 ; spectre A : pas de bande O–H. Seul l'acide citrique possède des liaisons O–H (le citral est un aldéhyde). Solubilités : limonène et citral très peu solubles dans l'eau, convenables dans l'acétate d'éthyle, grandes dans le cyclohexane ; acide citrique grande dans l'eau et dans l'acétate d'éthyle, nulle dans le cyclohexane. Miscibilité avec l'eau : acétate d'éthyle faible, cyclohexane nulle. CCM : l'extrait K donne une seule tache, à la même hauteur que l'acide citrique A.

### Fiche `le-kefir-de-fruit__Q10__000`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = −dCglu/dt.
    → à la place, l'élève commet cette erreur : Oublie le signe moins.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : v = k·Cglu².

### Fiche `le-kefir-de-fruit__Q10__001`
Question Q10 (0,5 pt) : À partir de la vitesse de disparition (ordre 1), montrer que dCglu/dt + k·Cglu = 0.
Corrigé (pour toi seulement) : v = −dCglu/dt et, à l'ordre 1, v = k·Cglu ⇒ −dCglu/dt = k·Cglu.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = −dCglu/dt.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre 1 : v = k·Cglu, d'où l'équation.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-kefir-de-fruit__Q11__001`
Question Q11 (0,5 pt) : Justifier que Cglu(t) = Cglu(0)·e^(−kt) est solution.
Corrigé (pour toi seulement) : dCglu/dt = −k·Cglu(0)·e^(−kt) ; donc dCglu/dt + k·Cglu = −kCglu(0)e^(−kt) + kCglu(0)e^(−kt) = 0.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Somme nulle vérifiée.

### Fiche `le-kefir-de-fruit__Q12__000`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ln Cglu = ln Cglu(0) − k·t.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q12__001`
Question Q12 (0,5 pt) : Justifier que le tracé de ln Cglu confirme une loi d'ordre 1.
Corrigé (pour toi seulement) : ln Cglu = ln Cglu(0) − k·t : fonction affine de t, cohérente avec la droite de la figure 3.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ln Cglu = ln Cglu(0) − k·t.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La figure montre une droite.

### Fiche `le-kefir-de-fruit__Q13__000`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
    → à la place, l'élève commet cette erreur : Prend Cglu(0) = −2,22.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent avec les 20 g.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-kefir-de-fruit__Q13__001`
Question Q13 (0,75 pt) : Calculer la masse de glucose initiale à partir de la modélisation. Commenter.
Corrigé (pour toi seulement) : ln Cglu(0) = −2,22 ⇒ Cglu(0) = e^−2,22 ≈ 0,109 mol/L ; m = 0,109×1,00×180,0 ≈ 19,5 g ≈ 20 g de la recette.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordonnée à l'origine −2,22, donc Cglu(0) = e^−2,22.
    → à la place, l'élève commet cette erreur : Utilise 10^−2,22.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 19,5 g.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cohérent avec les 20 g.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-kefir-de-fruit__Q14__000`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente avec les 24 h de la recette.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-kefir-de-fruit__Q14__001`
Question Q14 (0,75 pt) : Déterminer le temps de demi-réaction et conclure sur la recette (la boisson doit rester sucrée).
Corrigé (pour toi seulement) : k = 5,34×10^−6 s^−1 ; t1/2 = ln2/k ≈ 1,30×10^5 s ≈ 36 h. Après 24 h, il reste plus de la moitié du sucre ; au-delà de quelques jours, la boisson devient peu sucrée : il faut la consommer rapidement.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : k = 5,34×10^−6 s^−1 (opposé de la pente).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t1/2 ≈ 1,3×10^5 s ≈ 36 h.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion cohérente avec les 24 h de la recette.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-kefir-de-fruit__Q15__000`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = acide citrique, A = citral.

### Fiche `le-kefir-de-fruit__Q15__001`
Question Q15 (0,5 pt) : Attribuer les spectres A et B au citral et à l'acide citrique. Justifier.
Corrigé (pour toi seulement) : Le spectre B présente une bande O–H forte et large (3 200–3 400 cm^−1) : acide citrique, seule molécule avec des O–H. Le spectre A correspond au citral.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H large sur le spectre B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B = acide citrique, A = citral.

### Fiche `le-kefir-de-fruit__Q16__000`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q16__001`
Question Q16 (0,5 pt) : Choisir le solvant le plus approprié pour extraire simultanément citral, acide citrique et limonène. Justifier.
Corrigé (pour toi seulement) : L'acétate d'éthyle : il dissout les trois espèces et est peu miscible avec l'eau. L'eau ne peut pas servir à séparer, et le cyclohexane ne dissout pas l'acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critères : solubilité des trois espèces et non-miscibilité avec l'eau.
    → à la place, l'élève commet cette erreur : Ignore le critère de miscibilité.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acétate d'éthyle.

### Fiche `le-kefir-de-fruit__Q17__000`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Même hauteur de migration que A : acide citrique.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `le-kefir-de-fruit__Q17__001`
Question Q17 (0,25 pt) : Déterminer, avec la CCM, l'espèce du citron présente dans le kéfir et responsable du goût acidulé.
Corrigé (pour toi seulement) : Une seule tache dans K, à la même hauteur que A : acide citrique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même hauteur de migration que A : acide citrique.

### Fiche `le-kefir-de-fruit__Q2__000`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V1 = 250.0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).

### Fiche `le-kefir-de-fruit__Q2__001`
Question Q2 (0,5 pt) : Compléter les lignes 4 et 5 du programme par une valeur numérique.
Corrigé (pour toi seulement) : V1 = 250.0 (mL) ; C = 1E-2 (mol/L).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V1 = 250.0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1E-2 (ou 0.01).

### Fiche `le-kefir-de-fruit__Q3__000`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q3__001`
Question Q3 (0,5 pt) : Compléter la ligne 7 par l'expression du volume à l'équivalence.
Corrigé (pour toi seulement) : À l'équivalence : C·VE = C1·V1 ⇒ VE = C1*V1/C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence C·VE = C1·V1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE = C1*V1/C.

### Fiche `le-kefir-de-fruit__Q4__000`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 0 au départ, C·VE ensuite (constant après l'équivalence).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion mL → L (×0.001).

### Fiche `le-kefir-de-fruit__Q4__001`
Question Q4 (0,5 pt) : Compléter la ligne 15 (quantité d'AgCl formé pour V = 0, VE et Vmax).
Corrigé (pour toi seulement) : nproduit = [0, C*VE*0.001, C*VE*0.001] : rien au départ ; à l'équivalence et au-delà, AgCl formé = Ag+ versé jusqu'à l'équivalence.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 0 au départ, C·VE ensuite (constant après l'équivalence).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion mL → L (×0.001).
    → à la place, l'élève commet cette erreur : Oublie la conversion des mL.

### Fiche `le-kefir-de-fruit__Q6__001`
Question Q6 (0,75 pt) : Interpréter qualitativement l'évolution de la conductivité au cours du titrage.
Corrigé (pour toi seulement) : Avant l'équivalence : chaque Cl− consommé est remplacé par un NO3−, de conductivité molaire légèrement plus faible : σ diminue légèrement. Après : Ag+ et NO3− s'accumulent : σ augmente.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Remplacement de Cl− par NO3−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ(NO3−) < λ(Cl−), donc diminution.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Après l'équivalence : accumulation d'Ag+ et NO3−, donc augmentation.

### Fiche `le-kefir-de-fruit__Q7__000`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 10,8 mL (intersection des droites).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 1,5×10^−2 g/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Très inférieur à 2 g/L : utilisable.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `le-kefir-de-fruit__Q7__001`
Question Q7 (1 pt) : Déterminer la concentration en masse en ions chlorure de l'eau du robinet et conclure sur son utilisation. (Résolution de problème.)
Corrigé (pour toi seulement) : VE = 10,8 mL ; C1 = C·VE/V1 ; Cm = C·VE·M/V1 = 1,00×10^−2×10,8×35,5/250,0 ≈ 1,53×10^−2 g/L ≪ 2 g/L : eau utilisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 10,8 mL (intersection des droites).
    → à la place, l'élève commet cette erreur : Lit le minimum de σ de façon imprécise (ou 15 mL).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Cm = C·VE·M(Cl)/V1.
    → à la place, l'élève commet cette erreur : Oublie de multiplier par M.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−2 g/L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Très inférieur à 2 g/L : utilisable.

### Fiche `le-kefir-de-fruit__Q8__000`
Question Q8 (0,25 pt) : Citer une autre méthode pour suivre la cinétique de la fermentation.
Corrigé (pour toi seulement) : Suivi de la pression (CO2 formé) en récipient clos, ou du volume de gaz dégagé, ou de la masse du système.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode pertinente (pression ou volume de CO2, masse…).
    → à la place, l'élève commet cette erreur : Propose une CCM.
