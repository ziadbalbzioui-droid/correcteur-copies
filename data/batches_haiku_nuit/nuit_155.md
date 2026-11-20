# Lot 155 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_155.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `securite-acoustique__Q4__008`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
    → à la place, l'élève commet cette erreur : Utilise 10·log au lieu de 20·log.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `securite-acoustique__Q4__009`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 75 dB.

### Fiche `securite-acoustique__Q4__010`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d2 ≈ 1,14×10^3 m (échelle utilisée).
    → à la place, l'élève commet cette erreur : Prend d2 = 11,4 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
    → à la place, l'élève commet cette erreur : Utilise 10·log au lieu de 20·log.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `securite-acoustique__Q4__011`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d2 ≈ 1,14×10^3 m (échelle utilisée).
    → à la place, l'élève commet cette erreur : Prend d2 = 11,4 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L2 = L1 − 20·log(d2/d1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `securite-acoustique__Q4__012`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d2 ≈ 1,14×10^3 m (échelle utilisée).
    → à la place, l'élève commet cette erreur : Prend d2 = 11,4 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
    → à la place, l'élève commet cette erreur : Utilise 10·log au lieu de 20·log.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `securite-acoustique__Q4__013`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `securite-acoustique__Q4__014`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.

### Fiche `securite-acoustique__Q4__015`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d2 ≈ 1,14×10^3 m (échelle utilisée).
    → à la place, l'élève commet cette erreur : Prend d2 = 11,4 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
    → à la place, l'élève commet cette erreur : Utilise 10·log au lieu de 20·log.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `securite-acoustique__Q4__016`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L2 = L1 − 20·log(d2/d1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 75 dB.

### Fiche `securite-acoustique__Q4__017`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.

### Fiche `securite-acoustique__Q5__002`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil de 80 dB.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__003`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__004`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__005`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil de 80 dB.
    → à la place, l'élève commet cette erreur : Compare au seuil de 135 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__006`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__007`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil de 80 dB.
    → à la place, l'élève commet cette erreur : Compare au seuil de 135 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de risque lié au niveau.
    → à la place, l'élève commet cette erreur : Conclut à un danger auditif.

### Fiche `securite-acoustique__Q5__008`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil de 80 dB.
    → à la place, l'élève commet cette erreur : Compare au seuil de 135 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de risque lié au niveau.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `securite-acoustique__Q5__009`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil de 80 dB.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__010`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__011`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__012`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de risque lié au niveau.
    → à la place, l'élève commet cette erreur : Conclut à un danger auditif.

### Fiche `securite-acoustique__Q5__013`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil de 80 dB.
    → à la place, l'élève commet cette erreur : Compare au seuil de 135 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__014`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de risque lié au niveau.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `securite-acoustique__Q5__015`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q5__016`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison au seuil de 80 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pas de risque lié au niveau.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `securite-acoustique__Q5__017`
Question Q5 (0,5 pt) : Déterminer si les détonations présentent un risque sonore pour les habitants. Expliquer.
Corrigé (pour toi seulement) : 75 dB < 80 dB : pas de risque lié au niveau sonore d'après le document 1.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison au seuil de 80 dB.
    → à la place, l'élève commet cette erreur : Compare au seuil de 135 dB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pas de risque lié au niveau.

### Fiche `securite-acoustique__Q6__002`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : εS = 10 dB.
    → à la place, l'élève commet cette erreur : Fait le rapport 75/65.

### Fiche `securite-acoustique__Q6__003`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : εS = 10 dB.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `securite-acoustique__Q6__004`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__005`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : εS = 10 dB.

### Fiche `securite-acoustique__Q6__006`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__007`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__008`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__009`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__010`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__011`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : εS = 10 dB.
    → à la place, l'élève commet cette erreur : Fait le rapport 75/65.

### Fiche `securite-acoustique__Q6__012`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__013`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__014`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q6__015`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : εS = 10 dB.

### Fiche `securite-acoustique__Q6__016`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : εS = 10 dB.

### Fiche `securite-acoustique__Q6__017`
Question Q6 (0,25 pt) : Calculer l'émergence sonore εS à l'habitation (LH = 65 dB, L2 = 75 dB).
Corrigé (pour toi seulement) : εS = 75 − 65 = 10 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : εS = 10 dB.

### Fiche `securite-acoustique__Q7__002`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux limites de +5 dB et +3 dB.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non conforme : nuisance ou stress.
    → à la place, l'élève commet cette erreur : Conclut conforme.

### Fiche `securite-acoustique__Q7__003`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux limites de +5 dB et +3 dB.
    → à la place, l'élève commet cette erreur : Pas de comparaison chiffrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non conforme : nuisance ou stress.
    → à la place, l'élève commet cette erreur : Conclut conforme.

### Fiche `securite-acoustique__Q7__004`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux limites de +5 dB et +3 dB.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non conforme : nuisance ou stress.
    → à la place, l'élève commet cette erreur : Conclut conforme.

### Fiche `securite-acoustique__Q7__005`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux limites de +5 dB et +3 dB.
    → à la place, l'élève commet cette erreur : Pas de comparaison chiffrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non conforme : nuisance ou stress.
    → à la place, l'élève commet cette erreur : Conclut conforme.

### Fiche `securite-acoustique__Q7__006`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux limites de +5 dB et +3 dB.
    → à la place, l'élève commet cette erreur : Pas de comparaison chiffrée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non conforme : nuisance ou stress.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `securite-acoustique__Q7__007`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux limites de +5 dB et +3 dB.
    → à la place, l'élève commet cette erreur : Pas de comparaison chiffrée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non conforme : nuisance ou stress.

### Fiche `securite-acoustique__Q7__008`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non conforme : nuisance ou stress.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `securite-acoustique__Q7__009`
Question Q7 (0,5 pt) : Commenter ce résultat au regard du code de la santé publique.
Corrigé (pour toi seulement) : 10 dB > 5 dB (jour) et 3 dB (nuit) : émergence trop forte, source de stress pour les habitants.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux limites de +5 dB et +3 dB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Non conforme : nuisance ou stress.
    → à la place, l'élève commet cette erreur : Conclut conforme.
