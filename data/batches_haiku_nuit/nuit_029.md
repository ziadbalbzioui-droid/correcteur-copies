# Lot 029 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_029.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Datation d'une roche lunaire (Apollo 17)
Contexte et données : Datation par la méthode rubidium-strontium d'une roche lunaire rapportée par Apollo 17. Noyaux : Rb-86 (Z=37, A=86), Rb-87 (Z=37, A=87), Sr-86 (Z=38, A=86), Sr-87 (Z=38, A=87). Demi-vie du rubidium 87 : t1/2 = 4,88×10^10 ans. Le rubidium 87 se désintègre en strontium 87 stable. Loi de décroissance (relation 1) : N(t) = N0·exp(−λt). Modélisation des mesures (figure 1) : y = 0,0650·x + 0,6990 avec y = N(Sr87)/N(Sr86) et x = N(Rb87)/N(Sr86). Relation théorique : y = (exp(λ·tR) − 1)·x + [N(Sr87)/N(Sr86)]0.

### Fiche `datation__Q4__012`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q4__013`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q4__014`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).

### Fiche `datation__Q4__015`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).
    → à la place, l'élève commet cette erreur : Parle de « la moitié de la durée de vie » de l'élément.

### Fiche `datation__Q4__016`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).
    → à la place, l'élève commet cette erreur : Parle de « la moitié de la durée de vie » de l'élément.

### Fiche `datation__Q4__017`
Question Q4 (0,5 pt) : Donner une définition du temps de demi-vie t1/2 d'un isotope radioactif.
Corrigé (pour toi seulement) : Durée au bout de laquelle la moitié des noyaux radioactifs initialement présents dans l'échantillon se sont désintégrés : N(t1/2) = N0/2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés (ou N(t1/2) = N0/2).
    → à la place, l'élève commet cette erreur : Dit « le temps pour que tous les noyaux se désintègrent ».

### Fiche `datation__Q5__002`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__003`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
    → à la place, l'élève commet cette erreur : Part directement du résultat à démontrer (raisonnement circulaire).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
    → à la place, l'élève commet cette erreur : Passe au log décimal (log) au lieu du ln.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.
    → à la place, l'élève commet cette erreur : Oublie le signe moins et écrit ln(1/2) = ln 2.

### Fiche `datation__Q5__004`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
    → à la place, l'élève commet cette erreur : Part directement du résultat à démontrer (raisonnement circulaire).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `datation__Q5__005`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Partir de exp(λ·t1/2) = 2 directement.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__006`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__007`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__008`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__009`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__010`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__011`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__012`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
    → à la place, l'élève commet cette erreur : Part directement du résultat à démontrer (raisonnement circulaire).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__013`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
    → à la place, l'élève commet cette erreur : Passe au log décimal (log) au lieu du ln.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.
    → à la place, l'élève commet cette erreur : Oublie le signe moins et écrit ln(1/2) = ln 2.

### Fiche `datation__Q5__014`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Partir de exp(λ·t1/2) = 2 directement.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q5__015`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.
    → à la place, l'élève commet cette erreur : Oublie le signe moins et écrit ln(1/2) = ln 2.

### Fiche `datation__Q5__016`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `datation__Q5__017`
Question Q5 (0,75 pt) : Montrer, à partir de la relation 1, que t1/2 et λ sont liés par t1/2 = ln(2)/λ.
Corrigé (pour toi seulement) : N(t1/2) = N0/2 ⇒ N0·exp(−λ·t1/2) = N0/2 ⇒ exp(−λ·t1/2) = 1/2 ⇒ −λ·t1/2 = ln(1/2) = −ln 2 ⇒ t1/2 = ln 2 / λ.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Point de départ : N(t1/2) = N0/2 injecté dans la relation 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : exp(−λ·t1/2) = 1/2 puis passage au logarithme népérien.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Gestion correcte du signe (ln(1/2) = −ln 2) et conclusion t1/2 = ln2/λ.

### Fiche `datation__Q6__002`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).
    → à la place, l'élève commet cette erreur : Ne commente pas le résultat ou affirme que la roche est plus vieille que l'Univers sans s'en étonner.

### Fiche `datation__Q6__003`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
    → à la place, l'élève commet cette erreur : Identifie l'ordonnée à l'origine 0,6990 à exp(λ·tR) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Écrit tR = ln(0,0650)/λ (oubli du +1), d'où un âge négatif.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur tR ≈ 4,4×10^9 ans.
    → à la place, l'élève commet cette erreur : Utilise λ = t1/2/ln2 (relation inversée), valeur absurde.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `datation__Q6__004`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__005`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur tR ≈ 4,4×10^9 ans.
    → à la place, l'élève commet cette erreur : Utilise λ = t1/2/ln2 (relation inversée), valeur absurde.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__006`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__007`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur tR ≈ 4,4×10^9 ans.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__008`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Calcul de λ numériquement d'abord (λ ≈ 1,42×10^−11 an^−1) puis tR.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__009`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__010`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
    → à la place, l'élève commet cette erreur : Identifie l'ordonnée à l'origine 0,6990 à exp(λ·tR) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `datation__Q6__011`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).
    → à la place, l'élève commet cette erreur : Ne commente pas le résultat ou affirme que la roche est plus vieille que l'Univers sans s'en étonner.

### Fiche `datation__Q6__012`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : Calcul de λ numériquement d'abord (λ ≈ 1,42×10^−11 an^−1) puis tR.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__013`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__014`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__015`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité (années) et nombre de chiffres significatifs cohérent.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).

### Fiche `datation__Q6__016`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
    → à la place, l'élève commet cette erreur : Identifie l'ordonnée à l'origine 0,6990 à exp(λ·tR) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
    → à la place, l'élève commet cette erreur : Écrit tR = ln(0,0650)/λ (oubli du +1), d'où un âge négatif.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur tR ≈ 4,4×10^9 ans.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `datation__Q6__017`
Question Q6 (1,25 pt) : Déterminer l'âge tR de la roche prélevée sur la Lune en exploitant l'ensemble des données. Commenter. (Résolution de problème : la démarche est évaluée.)
Corrigé (pour toi seulement) : Par identification des coefficients directeurs : exp(λ·tR) − 1 = 0,0650 ⇒ tR = ln(1,0650)/λ = ln(1,0650)·t1/2/ln 2 = ln(1,0650)×4,88×10^10/ln 2 ≈ 4,43×10^9 ans. Commentaire : roche de plus de 4 milliards d'années, cohérent avec l'âge du système solaire / légèrement inférieur à l'âge de la Terre (4,5 Ga).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification : coefficient directeur 0,0650 = exp(λ·tR) − 1.
    → à la place, l'élève commet cette erreur : Identifie l'ordonnée à l'origine 0,6990 à exp(λ·tR) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Expression littérale tR = ln(1,0650)/λ avec λ = ln2/t1/2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur tR ≈ 4,4×10^9 ans.
    → à la place, l'élève commet cette erreur : Utilise λ = t1/2/ln2 (relation inversée), valeur absurde.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité (années) et nombre de chiffres significatifs cohérent.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire pertinent (comparaison à l'âge de la Terre/système solaire, ordre de grandeur cohérent).
    → à la place, l'élève commet cette erreur : Ne commente pas le résultat ou affirme que la roche est plus vieille que l'Univers sans s'en étonner.

---
## Exercice : Des batteries à flux redox organiques
Contexte et données : Batterie à flux : deux réservoirs d'électrolytes, une cellule électrochimique et une membrane laissant passer les ions H+. Couples BQDS/H2BQDS et AQS/H2AQS. Décharge : BQDS + H2AQS → H2BQDS + AQS. Figure 1 : l'électrolyte 1 est du côté de l'électrode positive, l'électrolyte 2 du côté de l'électrode négative. Cellule : 250 A pendant 6,0 h ; concentrations apportées en BQDS et H2AQS : 1,0 mol/L ; seuls 70 % des électrons contribuent au courant. NA = 6,02×10^23 ; e = 1,6×10^−19 C ; F = 96 500 C/mol. Système de 60 cellules en série : Usystème = 60 V, I = 250 A. Seuil du marché : énergie volumique d'au moins 10 Wh/L (énergie / volume total d'électrolytes).

### Fiche `des-batteries-a-flux-redox-organiques__Q10__002`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__003`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__004`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__005`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__006`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__007`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : > 10 Wh/L : oui.
    → à la place, l'élève commet cette erreur : Pas de comparaison au seuil.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__008`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__009`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__010`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : EV ≈ 19 Wh/L (volume total des deux électrolytes).
    → à la place, l'élève commet cette erreur : Divise par un seul volume (38 Wh/L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : > 10 Wh/L : oui.
    → à la place, l'élève commet cette erreur : Pas de comparaison au seuil.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__011`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : EV ≈ 19 Wh/L (volume total des deux électrolytes).
    → à la place, l'élève commet cette erreur : Divise par un seul volume (38 Wh/L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : > 10 Wh/L : oui.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__012`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : > 10 Wh/L : oui.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `des-batteries-a-flux-redox-organiques__Q10__013`
Question Q10 (0,5 pt) : Déterminer si la batterie peut se positionner sur le marché (au moins 10 Wh/L). Justifier.
Corrigé (pour toi seulement) : EV = 9,0×10^4/(2,4×10^3 + 2,4×10^3) ≈ 19 Wh/L > 10 Wh/L : oui.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : EV ≈ 19 Wh/L (volume total des deux électrolytes).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : > 10 Wh/L : oui.
    → à la place, l'élève commet cette erreur : Pas de comparaison au seuil.
