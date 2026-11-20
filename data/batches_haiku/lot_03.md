# Lot 03 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_03.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Datation d'une roche du site de Meymac
Contexte et données : Datation au strontium 87 issu de la désintégration du rubidium 87. Données : t1/2(Rb87) = 49,2×10^9 a ; λ = 1,41×10^−11 a^−1 ; datation d'un échantillon de 1 g possible tant qu'il reste au moins Nmin = 2,0×10^9 noyaux de Rb87. Extrait du diagramme (N,Z) : la flèche part de Rb(87,37) vers Sr(87,38). Échantillon de 1 g contenant à sa formation NRb(0) = 5,8×10^20 noyaux ; le rapport 5,8×10^20 / 2,0×10^9 est compris entre 2^38 et 2^39. Le site a plusieurs centaines de millions d'années. Équation différentielle : dNRb/dt = −λ·NRb. Équation 1 : NSr(t) = NSr(0) + NSr formé(t). Équation 3 : y = b + (e^(λt) − 1)·x. Modélisation des mesures (figure 1) : y = 0,7105 + 0,0042·x.

### Fiche `datation-d-une-roche__Q5__001`
Question Q5 (0,75 pt) : Déterminer, en justifiant, le nombre maximal de demi-vies après lequel il reste suffisamment de rubidium 87 pour le détecter (5,8×10^20 / 2,0×10^9 compris entre 2^38 et 2^39).
Corrigé (pour toi seulement) : Après n demi-vies, N = N0/2^n. Il faut N0/2^n ≥ Nmin, soit 2^n ≤ N0/Nmin. Comme 2^38 < N0/Nmin < 2^39, n max = 38.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation N(n·t1/2) = N0/2^n.
    → à la place, l'élève commet cette erreur : Écrit N = N0/(2n) au lieu de N0/2^n.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition N ≥ Nmin traduite en 2^n ≤ N0/Nmin.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n max = 38 (et non 39), justifié par l'encadrement.

### Fiche `datation-d-une-roche__Q6__000`
Question Q6 (0,5 pt) : Justifier que le rubidium 87 est adapté pour dater un échantillon de 1 g de roche du site de Meymac.
Corrigé (pour toi seulement) : Datation possible jusqu'à 38·t1/2 = 38×49,2×10^9 ≈ 1,9×10^12 a, très supérieur à l'âge du site (quelques 10^8 a).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Durée maximale 38×t1/2 ≈ 1,9×10^12 a.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec l'âge du site (centaines de millions d'années) → adapté.

### Fiche `datation-d-une-roche__Q7__000`
Question Q7 (0,5 pt) : Vérifier que NRb(t) = NRb(0)·e^(−λt) est solution de dNRb/dt = −λ·NRb.
Corrigé (pour toi seulement) : dNRb/dt = NRb(0)·(−λ)·e^(−λt) = −λ·NRb(t) : l'équation est vérifiée.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dérivée correcte : −λ·NRb(0)·e^(−λt).
    → à la place, l'élève commet cette erreur : Dérivée sans le facteur −λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conclusion : on retrouve −λ·NRb(t), donc solution.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `datation-d-une-roche__Q8__000`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture Nmin = NRb(0)·e^(−λ·tf).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Passage au ln correct.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).

### Fiche `datation-d-une-roche__Q8__001`
Question Q8 (0,75 pt) : Déterminer l'expression de tf (date où il reste Nmin noyaux) en fonction de Nmin, NRb(0) et λ.
Corrigé (pour toi seulement) : Nmin = NRb(0)·e^(−λ·tf) ⇒ ln(Nmin/NRb(0)) = −λ·tf ⇒ tf = −(1/λ)·ln(Nmin/NRb(0)) = (1/λ)·ln(NRb(0)/Nmin).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écriture Nmin = NRb(0)·e^(−λ·tf).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Passage au ln correct.
    → à la place, l'élève commet cette erreur : ln(a·e^b) développé incorrectement.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression finale tf = (1/λ)·ln(NRb(0)/Nmin) (signe correct).
    → à la place, l'élève commet cette erreur : tf = (1/λ)·ln(Nmin/NRb(0)) (signe faux, durée négative).

### Fiche `datation-d-une-roche__Q9__000`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tf ≈ 1,9×10^12 a.
    → à la place, l'élève commet cette erreur : Utilise log décimal, trouve ≈ 8×10^11 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec Q6.

### Fiche `datation-d-une-roche__Q9__001`
Question Q9 (0,5 pt) : Calculer la valeur de tf puis la comparer à la réponse de Q6. Commenter.
Corrigé (pour toi seulement) : tf = (1/1,41×10^−11)·ln(5,8×10^20/2,0×10^9) ≈ 1,9×10^12 a : on retrouve la valeur de Q6.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tf ≈ 1,9×10^12 a.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison : même ordre de grandeur / même valeur que Q6.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec Q6.

---
## Exercice : Datation d'une roche lunaire (Apollo 17)
Contexte et données : Datation par la méthode rubidium-strontium d'une roche lunaire rapportée par Apollo 17. Noyaux : Rb-86 (Z=37, A=86), Rb-87 (Z=37, A=87), Sr-86 (Z=38, A=86), Sr-87 (Z=38, A=87). Demi-vie du rubidium 87 : t1/2 = 4,88×10^10 ans. Le rubidium 87 se désintègre en strontium 87 stable. Loi de décroissance (relation 1) : N(t) = N0·exp(−λt). Modélisation des mesures (figure 1) : y = 0,0650·x + 0,6990 avec y = N(Sr87)/N(Sr86) et x = N(Rb87)/N(Sr86). Relation théorique : y = (exp(λ·tR) − 1)·x + [N(Sr87)/N(Sr86)]0.

### Fiche `datation__Q1__000`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.

### Fiche `datation__Q1__001`
Question Q1 (0,5 pt) : Choisir, en justifiant, la paire de noyaux isotopes parmi (Rb-86 ; Sr-86) ou (Sr-86 ; Sr-87).
Corrigé (pour toi seulement) : Des isotopes ont le même nombre de protons Z mais des nombres de neutrons (donc A) différents. (Rb-86 ; Sr-86) : Z = 37 ≠ 38. (Sr-86 ; Sr-87) : même Z = 38, A différents → ce sont des isotopes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition des isotopes : même Z, nombre de neutrons (ou A) différent.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de (Sr-86 ; Sr-87) justifié par la comparaison des Z.
    → à la place, l'élève commet cette erreur : Donne la bonne paire sans aucune justification.

### Fiche `datation__Q2__000`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation correcte avec la particule e(0,−1).

### Fiche `datation__Q2__001`
Question Q2 (0,5 pt) : Écrire l'équation de la réaction de désintégration du rubidium 87 en strontium 87.
Corrigé (pour toi seulement) : Rb(87,37) → Sr(87,38) + e(0,−1), obtenue par conservation du nombre de charge (37 = 38 + Z → Z = −1) et du nombre de masse (A = 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des lois de conservation (charge et nombre de masse).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation correcte avec la particule e(0,−1).
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.

### Fiche `datation__Q3__001`
Question Q3 (0,5 pt) : En déduire le nom de la particule émise et le type de radioactivité mis en jeu.
Corrigé (pour toi seulement) : La particule émise est un électron ; il s'agit d'une radioactivité β−.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Particule émise : électron.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité β−.
    → à la place, l'élève commet cette erreur : Annonce une radioactivité β+.

### Fiche `datation__Q4__000`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q4__001`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q5__000`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__001`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q6__000`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
    → à la place, l'élève commet cette erreur : Identifie l'ordonnée à l'origine 0,6990 à exp(λ·tR) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).
    → à la place, l'élève commet cette erreur : Ne commente pas le résultat ou affirme que la roche est plus vieille que l'Univers sans s'en étonner.

### Fiche `datation__Q6__001`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
    → à la place, l'élève commet cette erreur : Identifie l'ordonnée à l'origine 0,6990 à exp(λ·tR) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

---
## Exercice : Des batteries à flux redox organiques
Contexte et données : Batterie à flux : deux réservoirs d'électrolytes, une cellule électrochimique et une membrane laissant passer les ions H+. Couples BQDS/H2BQDS et AQS/H2AQS. Décharge : BQDS + H2AQS → H2BQDS + AQS. Figure 1 : l'électrolyte 1 est du côté de l'électrode positive, l'électrolyte 2 du côté de l'électrode négative. Cellule : 250 A pendant 6,0 h ; concentrations apportées en BQDS et H2AQS : 1,0 mol/L ; seuls 70 % des électrons contribuent au courant. NA = 6,02×10^23 ; e = 1,6×10^−19 C ; F = 96 500 C/mol. Système de 60 cellules en série : Usystème = 60 V, I = 250 A. Seuil du marché : énergie volumique d'au moins 10 Wh/L (énergie / volume total d'électrolytes).

### Fiche `des-batteries-a-flux-redox-organiques__Q10__000`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__001`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q1__001`
Question Q1 (0,5 pt) : Écrire les deux demi-équations électroniques des couples mis en jeu.
Corrigé (pour toi seulement) : BQDS + 2H+ + 2e− = H2BQDS ; AQS + 2H+ + 2e− = H2AQS.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS + 2H+ + 2e− = H2BQDS.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AQS + 2H+ + 2e− = H2AQS.
    → à la place, l'élève commet cette erreur : Un seul électron.

### Fiche `des-batteries-a-flux-redox-organiques__Q2__000`
Question Q2 (0,5 pt) : Définir un oxydant ; identifier l'oxydant et le réducteur de la réaction de décharge.
Corrigé (pour toi seulement) : Espèce capable de capter des électrons. BQDS est réduit : oxydant ; H2AQS cède des électrons : réducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydant = espèce qui capte des électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS oxydant, H2AQS réducteur.

### Fiche `des-batteries-a-flux-redox-organiques__Q3__000`
Question Q3 (0,5 pt) : Déterminer si la solution de BQDS est l'électrolyte 1 ou 2 (polarités de la cellule). Justifier.
Corrigé (pour toi seulement) : À l'électrode positive, les électrons sont consommés (réduction). BQDS se réduit : c'est l'électrolyte 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Réduction (consommation d'électrons) à la borne positive.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : BQDS = électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__000`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ produits côté négatif et consommés côté positif.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'électrolyte 2 vers l'électrolyte 1.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `des-batteries-a-flux-redox-organiques__Q4__001`
Question Q4 (0,5 pt) : Déterminer le sens de circulation des ions H+ à travers la membrane. Justifier.
Corrigé (pour toi seulement) : Les H+ sont consommés du côté positif (électrolyte 1) et produits du côté négatif (électrolyte 2) : ils migrent de l'électrolyte 2 vers l'électrolyte 1 (électroneutralité).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : H+ produits côté négatif et consommés côté positif.
    → à la place, l'élève commet cette erreur : Dit que les H+ suivent les électrons dans le circuit.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De l'électrolyte 2 vers l'électrolyte 1.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__000`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q5__001`
Question Q5 (0,25 pt) : Montrer que la capacité de la cellule est proche de Q = 5,4×10^6 C.
Corrigé (pour toi seulement) : Q = I·Δt = 250×6,0×3 600 = 5,4×10^6 C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt avec Δt en s.

### Fiche `des-batteries-a-flux-redox-organiques__Q6__000`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vréel = Vth/0,70 ≈ 40 L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `des-batteries-a-flux-redox-organiques__Q6__001`
Question Q6 (1 pt) : Déterminer le volume de chaque électrolyte nécessaire, puis le volume réel (70 % des électrons utiles).
Corrigé (pour toi seulement) : n(e−) = Q/F ; n(BQDS) = n(e−)/2 = C·V ⇒ Vth = Q/(2F·C) = 5,4×10^6/(2×96 500×1,0) ≈ 28 L ; Vréel = 28/0,70 = 40 L (de même pour l'électrolyte 2).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(e−) = Q/F.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 2 : n(BQDS) = n(e−)/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vth ≈ 28 L.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Vréel = Vth/0,70 ≈ 40 L.

### Fiche `des-batteries-a-flux-redox-organiques__Q7__001`
Question Q7 (0,25 pt) : Déterminer le volume total de chaque électrolyte pour 60 cellules.
Corrigé (pour toi seulement) : 60×40 = 2,4×10^3 L par électrolyte.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2,4×10^3 L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__000`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Doubler la quantité de matière des électrolytes (volume ou concentration).

### Fiche `des-batteries-a-flux-redox-organiques__Q8__001`
Question Q8 (0,5 pt) : Proposer une solution simple pour doubler la durée de fonctionnement à puissance constante.
Corrigé (pour toi seulement) : Doubler la quantité de réactifs : doubler le volume des réservoirs ou la concentration des électrolytes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Doubler la quantité de matière des électrolytes (volume ou concentration).
    → à la place, l'élève commet cette erreur : Propose de doubler le nombre de cellules (la puissance change).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__000`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P = 1,5×10^4 W.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = 9,0×10^4 Wh (Δt en h).

### Fiche `des-batteries-a-flux-redox-organiques__Q9__001`
Question Q9 (0,5 pt) : Déterminer la puissance du système et l'énergie produite en 6,0 h (en Wh).
Corrigé (pour toi seulement) : P = U·I = 60×250 = 1,5×10^4 W ; E = P·Δt = 1,5×10^4×6,0 = 9,0×10^4 Wh.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : P = 1,5×10^4 W.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = 9,0×10^4 Wh (Δt en h).

---
## Exercice : Des écoulements sanguins
Contexte et données : Bernoulli sur une ligne de courant : PA + ρ·g·zA + ½ρvA² = PB + ρ·g·zB + ½ρvB². 1 mmHg = différence de pression entre deux points d'une colonne de mercure immobile séparés de 1 mm. En statique, vA = vB = 0. ρsang = 1,05×10^3 kg/m³ ; ρHg = 13,6×10^3 kg/m³ ; g = 9,81 N/kg. Valve aortique modélisée par des cylindres de diamètres dA et dB, écoulement horizontal. Rétrécissement serré si : vitesse maximale > 4 m/s en sortie de valve ; différence de pression > 50 mmHg ; section en B < 1 cm². Patient : vA = 1,0 m/s, vB = 4,2 m/s, dA = 20,2 mm. Partie B, loi de Poiseuille : |ΔP| = R·Dv avec R = 64·η·L/(π·d^4) selon l'énoncé (R inversement proportionnelle à d^4). P1 (artère) = 16,0×10^3 Pa ; P2 (veine) = 1,3×10^3 Pa ; résistance d'un capillaire R = 1,0×10^16 SI ; débit dans l'artère 5×10^−6 m³/s ; le texte parle d'un réseau de plusieurs millions de capillaires ; sur la figure 3, le diamètre d'un capillaire est très inférieur à celui d'une artère ou d'une veine.

### Fiche `des-ecoulements-sanguins__Q1__001`
Question Q1 (0,75 pt) : À l'aide de Bernoulli en statique, montrer que 1,00 mmHg correspond à 133 Pa.
Corrigé (pour toi seulement) : vA = vB = 0 ⇒ PB − PA = ρHg·g·(zA − zB) = 13,6×10^3×9,81×1×10^−3 ≈ 133 Pa.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli avec vA = vB = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔP = ρHg·g·Δz.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 133 Pa avec Δz = 1×10^−3 m et ρ du mercure.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `des-ecoulements-sanguins__Q2__000`
Question Q2 (0,75 pt) : Déterminer la différence de pression PA − PB en pascals puis en mmHg (vA = 1,0 m/s, vB = 4,2 m/s).
Corrigé (pour toi seulement) : zA = zB ⇒ PA − PB = ½·ρsang·(vB² − vA²) = ½×1,05×10^3×(4,2² − 1,0²) ≈ 8,74×10^3 Pa ; 8,74×10^3/133 ≈ 65,7 mmHg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PA − PB = ½ρ(vB² − vA²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 8,7×10^3 Pa.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 66 mmHg (division par 133).

### Fiche `des-ecoulements-sanguins__Q3__000`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de pression vérifié (≈ 66 > 50 mmHg).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : SB ≈ 0,76 cm² (section avec le rayon dA/2).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les trois critères sont vérifiés : rétrécissement serré.

### Fiche `des-ecoulements-sanguins__Q3__001`
Question Q3 (1,25 pt) : Justifier que le patient a un rétrécissement aortique serré (dA = 20,2 mm). (Résolution de problème.)
Corrigé (pour toi seulement) : vB = 4,2 m/s > 4 m/s ✓ ; ΔP ≈ 65,7 mmHg > 50 mmHg ✓ ; conservation du débit : SB = SA·vA/vB = π(dA/2)²·vA/vB = π×(1,01 cm)²×1,0/4,2 ≈ 0,76 cm² < 1 cm² ✓. Les trois critères sont vérifiés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère de vitesse vérifié (4,2 > 4 m/s).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère de pression vérifié (≈ 66 > 50 mmHg).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conservation du débit : SB = SA·vA/vB.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : SB ≈ 0,76 cm² (section avec le rayon dA/2).
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Les trois critères sont vérifiés : rétrécissement serré.

### Fiche `des-ecoulements-sanguins__Q4__000`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Dit que R est proportionnelle à d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diamètre du capillaire bien plus petit (figure 3).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `des-ecoulements-sanguins__Q4__001`
Question Q4 (0,5 pt) : Expliquer pourquoi la résistance à l'écoulement dans un capillaire est très supérieure à celle d'une artère ou d'une veine.
Corrigé (pour toi seulement) : R est inversement proportionnelle à d^4 ; le diamètre d'un capillaire est bien plus petit que celui d'une artère ou d'une veine, donc sa résistance est beaucoup plus grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R inversement proportionnelle à d^4.
    → à la place, l'élève commet cette erreur : Dit que R est proportionnelle à d.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diamètre du capillaire bien plus petit (figure 3).
    → à la place, l'élève commet cette erreur : Invoque la longueur sans parler du diamètre.

### Fiche `des-ecoulements-sanguins__Q5__000`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
    → à la place, l'élève commet cette erreur : Dv = R·ΔP.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m³/s.

### Fiche `des-ecoulements-sanguins__Q5__001`
Question Q5 (0,75 pt) : Calculer le débit volumique du sang dans un capillaire.
Corrigé (pour toi seulement) : Dv = (P1 − P2)/R = (16,0 − 1,3)×10^3/1,0×10^16 ≈ 1,5×10^−12 m³/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dv = |ΔP|/R.
    → à la place, l'élève commet cette erreur : Dv = R·ΔP.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,5×10^−12.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m³/s.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).

### Fiche `des-ecoulements-sanguins__Q6__000`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC ≈ 3×10^6.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accord avec « plusieurs millions ».

### Fiche `des-ecoulements-sanguins__Q6__001`
Question Q6 (1 pt) : Montrer que le nombre NC de capillaires est en accord avec « plusieurs millions » (débit artériel 5×10^−6 m³/s).
Corrigé (pour toi seulement) : Le débit de l'artère se répartit : NC = Dv(artère)/Dv(capillaire) = 5×10^−6/1,5×10^−12 ≈ 3×10^6 capillaires : plusieurs millions.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Le débit de l'artère est la somme des débits des capillaires.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NC = Dv(artère)/Dv(capillaire).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NC ≈ 3×10^6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accord avec « plusieurs millions ».

---
## Exercice : Eau de Quinton
Contexte et données : Conductivités molaires ioniques (S·m²/mol) : Cl− 7,63×10^−3 ; Ag+ 6,19×10^−3 ; NO3− 7,14×10^−3 ; Na+ 5,01×10^−3. M(Cl) = 35,5 g/mol ; eau de mer bretonne : 19,4 g/L d'ions chlorure ; sang : 100 à 110 mmol/L ; isotonique si [Cl−] est dans cet intervalle. Eau de Quinton isotonique = eau commerciale (hypertonique, assimilée à l'eau de mer) diluée 5 fois. Titrage : V1 = 10,0 mL d'eau hypertonique + 200 mL d'eau, titrés par le nitrate d'argent C2 = 3,00×10^−1 mol/L ; précipité AgCl. Simulation Python (figure 2) : A diminue puis devient nulle après l'équivalence ; B nulle jusqu'à l'équivalence puis croît ; C croît en permanence ; D constante. Ligne 15 : V_E = … Figure A1 : la conductivité diminue puis augmente, équivalence à VE = 18,0 mL. u(C) = C·√((u(V1)/V1)² + (u(VE)/VE)² + (u(C2)/C2)²), avec u(VE) = 0,5 mL, u(V1) = 0,02 mL, u(C2) = 2×10^−3 mol/L.

### Fiche `eau-de-quinton__Q1__000`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q1__001`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q2__000`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `eau-de-quinton__Q2__001`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 ≈ 109 mmol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `eau-de-quinton__Q3__000`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__001`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).
