# Lot 156 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_156.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Sécurité acoustique (canon anti-grêle)
Contexte et données : Canon anti-grêle : puissance acoustique P = 503 W ; I = P/(4π·d²) ; I0 = 1,00×10^−12 W/m² ; L = 10·log(I/I0). Document 1 (bruits courts) : entre 135 et 137 dB, mise à disposition de protections individuelles (PICB), information et formation, examen audiométrique proposé ; entre 137 et 140 dB, port obligatoire des PICB… ; exposition quotidienne inférieure à 80 dB : pas d'obligation. L2 = L1 − 20·log(d2/d1). Sur le plan, la distance canon–habitation HC mesure 11,4 cm, à l'échelle 1 cm pour 100 m. Bruit ambiant à l'habitation : LH = 65 dB ; détonation mesurée à l'habitation : L2 = 75 dB. Émergence sonore εS = L(son) − L(ambiant), maximum +5 dB le jour et +3 dB la nuit. Document 2 : à 1 000 Hz, le coefficient d'absorption le plus élevé est celui de la mousse faces lisses (b). Le silencieux réduit le bruit de 14 dB.

### Fiche `securite-acoustique__Q7__010`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q7__011`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q7__012`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q7__013`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux limites de +5 dB et +3 dB.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q7__014`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux limites de +5 dB et +3 dB.
    → à la place, l'élève commet cette erreur : Pas de comparaison chiffrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non conforme : nuisance ou stress.
    → à la place, l'élève commet cette erreur : Conclut conforme.

### Fiche `securite-acoustique__Q7__015`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q7__016`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q7__017`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q8__002`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mousse faces lisses (b).

### Fiche `securite-acoustique__Q8__003`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `securite-acoustique__Q8__004`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `securite-acoustique__Q8__005`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Choisit la mousse mélamine sans justification.

### Fiche `securite-acoustique__Q8__006`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des coefficients à 1 000 Hz.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Choisit la mousse mélamine sans justification.

### Fiche `securite-acoustique__Q8__007`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `securite-acoustique__Q8__008`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des coefficients à 1 000 Hz.
    → à la place, l'élève commet cette erreur : Choisit d'après les hautes fréquences.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Choisit la mousse mélamine sans justification.

### Fiche `securite-acoustique__Q8__009`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Choisit la mousse mélamine sans justification.

### Fiche `securite-acoustique__Q8__010`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des coefficients à 1 000 Hz.
    → à la place, l'élève commet cette erreur : Choisit d'après les hautes fréquences.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `securite-acoustique__Q8__011`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lecture des coefficients à 1 000 Hz.
    → à la place, l'élève commet cette erreur : Choisit d'après les hautes fréquences.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mousse faces lisses (b).

### Fiche `securite-acoustique__Q8__012`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `securite-acoustique__Q8__013`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mousse faces lisses (b).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `securite-acoustique__Q8__014`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mousse faces lisses (b).

### Fiche `securite-acoustique__Q8__015`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mousse faces lisses (b).

### Fiche `securite-acoustique__Q8__016`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mousse faces lisses (b).

### Fiche `securite-acoustique__Q8__017`
Question Q8 (0,5 pt) : Choisir le matériau le plus adapté pour le silencieux (son d'environ 1 000 Hz). Justifier.
Corrigé (pour toi seulement) : Mousse faces lisses (b) : coefficient d'absorption le plus élevé à 1 000 Hz.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lecture des coefficients à 1 000 Hz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mousse faces lisses (b).

### Fiche `securite-acoustique__Q9__002`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au niveau ambiant (émergence ≤ 0).
    → à la place, l'élève commet cette erreur : Ne compare pas au niveau ambiant.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__003`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au niveau ambiant (émergence ≤ 0).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus de risque d'émergence (au moins le jour).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `securite-acoustique__Q9__004`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au niveau ambiant (émergence ≤ 0).
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__005`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au niveau ambiant (émergence ≤ 0).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__006`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 61 dB à l'habitation.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus de risque d'émergence (au moins le jour).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `securite-acoustique__Q9__007`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveau à 1 m réduit : 122 dB.
    → à la place, l'élève commet cette erreur : Soustrait 14 dB à l'émergence au lieu du niveau émis.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus de risque d'émergence (au moins le jour).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `securite-acoustique__Q9__008`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveau à 1 m réduit : 122 dB.
    → à la place, l'élève commet cette erreur : Soustrait 14 dB à l'émergence au lieu du niveau émis.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au niveau ambiant (émergence ≤ 0).
    → à la place, l'élève commet cette erreur : Ne compare pas au niveau ambiant.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus de risque d'émergence (au moins le jour).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `securite-acoustique__Q9__009`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__010`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__011`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__012`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveau à 1 m réduit : 122 dB.
    → à la place, l'élève commet cette erreur : Soustrait 14 dB à l'émergence au lieu du niveau émis.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au niveau ambiant (émergence ≤ 0).
    → à la place, l'élève commet cette erreur : Ne compare pas au niveau ambiant.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus de risque d'émergence (au moins le jour).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `securite-acoustique__Q9__013`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveau à 1 m réduit : 122 dB.
    → à la place, l'élève commet cette erreur : Soustrait 14 dB à l'émergence au lieu du niveau émis.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 61 dB à l'habitation.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__014`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : L2 = 75 − 14 = 61 dB directement.. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__015`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__016`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au niveau ambiant (émergence ≤ 0).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

### Fiche `securite-acoustique__Q9__017`
Question Q9 (1 pt) : Déterminer si le canon muni du silencieux (−14 dB) reste un facteur de risque à l'habitation selon le code de la santé publique. Justifier.
Corrigé (pour toi seulement) : L1 = 136 − 14 = 122 dB ; L2 = 122 − 20·log(1,14×10^3) ≈ 61 dB < 65 dB ambiant : émergence négative, plus de nuisance (au moins le jour).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Niveau à 1 m réduit : 122 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 61 dB à l'habitation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au niveau ambiant (émergence ≤ 0).
    → à la place, l'élève commet cette erreur : Ne compare pas au niveau ambiant.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus de risque d'émergence (au moins le jour).

---
## Exercice : Slam dunk au golf
Contexte et données : Radar placé derrière la joueuse : fE = 21,125 GHz ; |Δf| = 2·fE·v/c ; mesure |Δf| = 4 225 Hz. c = 3,00×10^8 m/s ; g = 9,81 m/s². Balle de masse m = 46 g, centre de masse G à h = 3,0 cm du sol, à d = 1,5×10^2 m du trou ; vitesse initiale v0 faisant l'angle α avec Ox ; frottements et rotation négligés ; référentiel terrestre galiléen, repère (O, i, j) avec j vers le haut. Slam dunk : la balle tombe directement dans le trou (y(d) = 0). Joueuse amateure : α = 39°, v0 = 30 m/s.

### Fiche `slam-dunk-au-golf__Q1__002`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q1__003`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q1__004`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Répond « diffraction ».

### Fiche `slam-dunk-au-golf__Q1__005`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q1__006`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q1__007`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q1__008`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Répond « diffraction ».

### Fiche `slam-dunk-au-golf__Q1__009`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.

### Fiche `slam-dunk-au-golf__Q1__010`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Doppler.
    → à la place, l'élève commet cette erreur : Répond « effet photoélectrique ».

### Fiche `slam-dunk-au-golf__Q1__011`
Question Q1 (0,5 pt) : Nommer le phénomène physique lié au décalage de fréquence.
Corrigé (pour toi seulement) : L'effet Doppler.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Effet Doppler.
