# Lot 024 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_024.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `datation-d-une-roche__Q10__002`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NSr formé(t) = NRb(0) − NRb(t).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `datation-d-une-roche__Q10__003`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__004`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__005`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__006`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : chaque Rb désintégré donne un Sr.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__007`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : chaque Rb désintégré donne un Sr.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__008`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__009`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__010`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NSr formé(t) = NRb(0) − NRb(t).
    → à la place, l'élève commet cette erreur : NSr formé = NRb(t) − NRb(0) (signe inversé).

### Fiche `datation-d-une-roche__Q10__011`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : chaque Rb désintégré donne un Sr.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NSr formé(t) = NRb(0) − NRb(t).
    → à la place, l'élève commet cette erreur : NSr formé = NRb(t) − NRb(0) (signe inversé).

### Fiche `datation-d-une-roche__Q10__012`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : chaque Rb désintégré donne un Sr.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__013`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__014`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : chaque Rb désintégré donne un Sr.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__015`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Idée : chaque Rb désintégré donne un Sr.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__016`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : chaque Rb désintégré donne un Sr.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : NSr formé(t) = NRb(0) − NRb(t).

### Fiche `datation-d-une-roche__Q10__017`
Question Q10 (0,5 pt) : Donner la relation entre NSr formé(t), NRb(0) et NRb(t).
Corrigé (pour toi seulement) : NSr formé(t) = NRb(0) − NRb(t).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Idée : chaque Rb désintégré donne un Sr.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : NSr formé(t) = NRb(0) − NRb(t).
    → à la place, l'élève commet cette erreur : NSr formé = NRb(0) + NRb(t).

### Fiche `datation-d-une-roche__Q11__002`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans démonstration.

### Fiche `datation-d-une-roche__Q11__003`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans démonstration.

### Fiche `datation-d-une-roche__Q11__004`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et factorisation aboutissant à l'égalité.

### Fiche `datation-d-une-roche__Q11__005`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et factorisation aboutissant à l'égalité.

### Fiche `datation-d-une-roche__Q11__006`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et factorisation aboutissant à l'égalité.

### Fiche `datation-d-une-roche__Q11__007`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et factorisation aboutissant à l'égalité.

### Fiche `datation-d-une-roche__Q11__008`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans démonstration.

### Fiche `datation-d-une-roche__Q11__009`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et factorisation aboutissant à l'égalité.

### Fiche `datation-d-une-roche__Q11__010`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exprimer NRb(0) = NRb(t)·e^(λt).
    → à la place, l'élève commet cette erreur : Écrit NRb(0) = NRb(t)·e^(−λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans démonstration.

### Fiche `datation-d-une-roche__Q11__011`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et factorisation aboutissant à l'égalité.

### Fiche `datation-d-une-roche__Q11__012`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans démonstration.

### Fiche `datation-d-une-roche__Q11__013`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exprimer NRb(0) = NRb(t)·e^(λt).
    → à la place, l'élève commet cette erreur : Écrit NRb(0) = NRb(t)·e^(−λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans démonstration.

### Fiche `datation-d-une-roche__Q11__014`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans démonstration.

### Fiche `datation-d-une-roche__Q11__015`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exprimer NRb(0) = NRb(t)·e^(λt).
    → à la place, l'élève commet cette erreur : Écrit NRb(0) = NRb(t)·e^(−λt).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Substitution et factorisation aboutissant à l'égalité.

### Fiche `datation-d-une-roche__Q11__016`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Exprimer NRb(0) = NRb(t)·e^(λt).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Recopie le résultat sans démonstration.

### Fiche `datation-d-une-roche__Q11__017`
Question Q11 (0,5 pt) : En déduire l'égalité NSr formé(t) = NRb(t)·(e^(λt) − 1).
Corrigé (pour toi seulement) : NRb(0) = NRb(t)·e^(λt) d'après la loi de décroissance, donc NSr formé = NRb(t)·e^(λt) − NRb(t) = NRb(t)·(e^(λt) − 1).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Exprimer NRb(0) = NRb(t)·e^(λt).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution et factorisation aboutissant à l'égalité.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.

### Fiche `datation-d-une-roche__Q12__002`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Identifie 0,7105 à e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__003`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Identifie 0,7105 à e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__004`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = ln(1,0042)/λ.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__005`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = ln(1,0042)/λ.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__006`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Identifie 0,7105 à e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 3,0×10^8 a avec unité.
    → à la place, l'élève commet cette erreur : Résultat sans unité ou en secondes sans conversion.

### Fiche `datation-d-une-roche__Q12__007`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Identifie 0,7105 à e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 3,0×10^8 a avec unité.
    → à la place, l'élève commet cette erreur : Résultat sans unité ou en secondes sans conversion.

### Fiche `datation-d-une-roche__Q12__008`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__009`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__010`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Identifie 0,7105 à e^(λt) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = ln(1,0042)/λ.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__011`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Identifie 0,7105 à e^(λt) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = ln(1,0042)/λ.
    → à la place, l'élève commet cette erreur : t = ln(0,0042)/λ (oubli du +1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 3,0×10^8 a avec unité.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `datation-d-une-roche__Q12__012`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__013`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Identifie 0,7105 à e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 3,0×10^8 a avec unité.
    → à la place, l'élève commet cette erreur : Résultat sans unité ou en secondes sans conversion.

### Fiche `datation-d-une-roche__Q12__014`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__015`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = ln(1,0042)/λ.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q12__016`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t = ln(1,0042)/λ.
    → à la place, l'élève commet cette erreur : t = ln(0,0042)/λ (oubli du +1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : t ≈ 3,0×10^8 a avec unité.
    → à la place, l'élève commet cette erreur : Résultat sans unité ou en secondes sans conversion.

### Fiche `datation-d-une-roche__Q12__017`
Question Q12 (0,75 pt) : Déterminer l'âge t_roche de la roche du site de Meymac (modélisation y = 0,7105 + 0,0042·x).
Corrigé (pour toi seulement) : Identification : e^(λt) − 1 = 0,0042 ⇒ t = ln(1,0042)/λ = ln(1,0042)/1,41×10^−11 ≈ 2,97×10^8 a, cohérent avec « plusieurs centaines de millions d'années ».
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification du coefficient directeur 0,0042 = e^(λt) − 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t = ln(1,0042)/λ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : t ≈ 3,0×10^8 a avec unité.

### Fiche `datation-d-une-roche__Q1__002`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.

### Fiche `datation-d-une-roche__Q1__003`
Question Q1 (0,25 pt) : Rappeler la définition de noyaux isotopes.
Corrigé (pour toi seulement) : Noyaux ayant le même nombre de protons Z mais des nombres de neutrons différents.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Même nombre de protons, nombre de neutrons différent.
