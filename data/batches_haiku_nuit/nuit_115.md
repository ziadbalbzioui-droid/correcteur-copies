# Lot 115 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_115.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le trombone de Koenig
Contexte et données : Deux tubes en U (un fixe, un mobile) ; un haut-parleur émet un son de fréquence fixe, un microphone relié à un oscilloscope mesure le signal en sortie. Ondes de même amplitude, sans amortissement. Décalage nul : chemins de même longueur. Expérience 1 : tube décalé de d ; expérience 2 : tube décalé de D. Figure 4 (oscilloscope) : CH1 (GBF) de grande amplitude, CH2 (microphone) d'amplitude quasi nulle ; l'expérience 1 correspond à une opposition de phase au niveau du microphone. Quand le tube mobile est tiré de D, chaque onde du tube mobile parcourt 2D de plus. D1 = 4,35 cm (plus petit décalage donnant des interférences constructives) pour f = 4 032 Hz. Programme Python (figure 5) : les lignes 8 et 9 forment une boucle qui calcule, pour chaque couple (Dk, k) mesuré, la célérité v = 2·Dk·f/k et l'ajoute à une liste ; Vson est ensuite la moyenne de ces valeurs ; la ligne 16 doit calculer Lambda.

### Fiche `le-trombone-de-koenig__Q6__008`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 2·Dk·f/k avec k = 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Aucun regard critique.

### Fiche `le-trombone-de-koenig__Q6__009`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 351 m/s (D converti en m).
    → à la place, l'élève commet cette erreur : Garde D en cm (v ≈ 35 000 m/s).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur cohérente avec la célérité du son dans l'air.

### Fiche `le-trombone-de-koenig__Q6__010`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur cohérente avec la célérité du son dans l'air.

### Fiche `le-trombone-de-koenig__Q6__011`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 2·Dk·f/k avec k = 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur cohérente avec la célérité du son dans l'air.

### Fiche `le-trombone-de-koenig__Q6__012`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 2·Dk·f/k avec k = 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-trombone-de-koenig__Q6__013`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.

### Fiche `le-trombone-de-koenig__Q6__014`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Prend k = 2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur cohérente avec la célérité du son dans l'air.

### Fiche `le-trombone-de-koenig__Q6__015`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Prend k = 2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v ≈ 351 m/s (D converti en m).
    → à la place, l'élève commet cette erreur : Garde D en cm (v ≈ 35 000 m/s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Valeur cohérente avec la célérité du son dans l'air.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `le-trombone-de-koenig__Q6__016`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = 2·Dk·f/k avec k = 1.
    → à la place, l'élève commet cette erreur : Prend k = 2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur cohérente avec la célérité du son dans l'air.

### Fiche `le-trombone-de-koenig__Q6__017`
Question Q6 (0,75 pt) : En déduire la célérité de l'onde sonore (D1 = 4,35 cm, f = 4 032 Hz).
Corrigé (pour toi seulement) : k = 1 : v = 2·D1·f = 2×4,35×10^−2×4 032 ≈ 351 m/s, cohérent avec la célérité du son dans l'air (≈ 340 m/s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = 2·Dk·f/k avec k = 1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v ≈ 351 m/s (D converti en m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Valeur cohérente avec la célérité du son dans l'air.

### Fiche `le-trombone-de-koenig__Q7__002`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__003`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Boucle sur toutes les mesures.
    → à la place, l'élève commet cette erreur : Paraphrase le code sans expliquer son intérêt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).
    → à la place, l'élève commet cette erreur : Dit que ces lignes « affichent le graphique ».

### Fiche `le-trombone-de-koenig__Q7__004`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__005`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Boucle sur toutes les mesures.
    → à la place, l'élève commet cette erreur : Paraphrase le code sans expliquer son intérêt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__006`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__007`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__008`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Boucle sur toutes les mesures.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__009`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__010`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).
    → à la place, l'élève commet cette erreur : Dit que ces lignes « affichent le graphique ».

### Fiche `le-trombone-de-koenig__Q7__011`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Boucle sur toutes les mesures.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__012`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).
    → à la place, l'élève commet cette erreur : Dit que ces lignes « affichent le graphique ».

### Fiche `le-trombone-de-koenig__Q7__013`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Boucle sur toutes les mesures.
    → à la place, l'élève commet cette erreur : Paraphrase le code sans expliquer son intérêt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).
    → à la place, l'élève commet cette erreur : Dit que ces lignes « affichent le graphique ».

### Fiche `le-trombone-de-koenig__Q7__014`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__015`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Boucle sur toutes les mesures.
    → à la place, l'élève commet cette erreur : Paraphrase le code sans expliquer son intérêt.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__016`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).

### Fiche `le-trombone-de-koenig__Q7__017`
Question Q7 (0,5 pt) : Expliquer l'intérêt des lignes 8 et 9 du programme.
Corrigé (pour toi seulement) : La boucle calcule la célérité v = 2·Dk·f/k pour chaque mesure (chaque couple Dk, k) et stocke les valeurs, ce qui permet ensuite d'en faire la moyenne.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Boucle sur toutes les mesures.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Calcul de v pour chaque Dk afin d'exploiter toutes les mesures (moyenne).
    → à la place, l'élève commet cette erreur : Dit que ces lignes « affichent le graphique ».

### Fiche `le-trombone-de-koenig__Q8__002`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des noms de variables du programme (Vson, f).

### Fiche `le-trombone-de-koenig__Q8__003`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).
    → à la place, l'élève commet cette erreur : Utilise un nom de variable inexistant (c, v).

### Fiche `le-trombone-de-koenig__Q8__004`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des noms de variables du programme (Vson, f).

### Fiche `le-trombone-de-koenig__Q8__005`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).
    → à la place, l'élève commet cette erreur : Utilise un nom de variable inexistant (c, v).

### Fiche `le-trombone-de-koenig__Q8__006`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation λ = v/f.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des noms de variables du programme (Vson, f).

### Fiche `le-trombone-de-koenig__Q8__007`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation λ = v/f.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des noms de variables du programme (Vson, f).

### Fiche `le-trombone-de-koenig__Q8__008`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des noms de variables du programme (Vson, f).

### Fiche `le-trombone-de-koenig__Q8__009`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des noms de variables du programme (Vson, f).

### Fiche `le-trombone-de-koenig__Q8__010`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation λ = v/f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).

### Fiche `le-trombone-de-koenig__Q8__011`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).
    → à la place, l'élève commet cette erreur : Utilise un nom de variable inexistant (c, v).

### Fiche `le-trombone-de-koenig__Q8__012`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation λ = v/f.
    → à la place, l'élève commet cette erreur : Lambda = Vson * f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.

### Fiche `le-trombone-de-koenig__Q8__013`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).
    → à la place, l'élève commet cette erreur : Utilise un nom de variable inexistant (c, v).

### Fiche `le-trombone-de-koenig__Q8__014`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des noms de variables du programme (Vson, f).

### Fiche `le-trombone-de-koenig__Q8__015`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation λ = v/f.
    → à la place, l'élève commet cette erreur : Lambda = Vson * f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).
    → à la place, l'élève commet cette erreur : Utilise un nom de variable inexistant (c, v).

### Fiche `le-trombone-de-koenig__Q8__016`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Utilisation des noms de variables du programme (Vson, f).

### Fiche `le-trombone-de-koenig__Q8__017`
Question Q8 (0,75 pt) : Proposer à la ligne 16 une formule permettant de calculer la longueur d'onde Lambda.
Corrigé (pour toi seulement) : Lambda = Vson / f
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Relation λ = v/f.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Utilisation des noms de variables du programme (Vson, f).
    → à la place, l'élève commet cette erreur : Utilise un nom de variable inexistant (c, v).

---
## Exercice : Les pluies acides
Contexte et données : M(CaCO3) = 100,1 g/mol ; M(SO2) = 64,1 g/mol ; R = 8,31 J·K^−1·mol^−1 ; c° = 1 mol/L. Pluie non polluée : pH ≈ 5,6 ; [CO2(aq)] = 1,3×10^−5 mol/L à l'équilibre. Figure 1 (distribution) : les courbes de CO2(aq) et HCO3− se croisent à pH ≈ 6,3–6,4. Acide nitrique : solution commerciale c0 = 15,2 mol/L diluée 400 fois pour obtenir 2,00 L ; pH mesuré : 1,42. Simulation : fiole de 330 mL avec 50 mL d'acide chlorhydrique (volume de gaz 280 mL), T = 295 K, 2,0 g de CaCO3. Expérience 1 : HCl à 1,0×10^−1 mol/L, CaCO3 en poudre, t1/2 à déterminer ; expérience 2 : 2,0×10^−1 mol/L, poudre, t1/2 = 80 s ; expérience 3 : 2,0×10^−1 mol/L, morceaux, t1/2 = 1,6×10^3 s. CaCO3 + 2H3O+ → CO2(g) + Ca2+ + 3H2O, totale ; pCO2 = n·R·T/V. Figure 3 (expérience 1) : pCO2 tend vers 2,2×10^4 Pa ; pCO2 = 1,1×10^4 Pa à t ≈ 250 s. Normes SO2 : objectif de qualité 50 µg/m³ (moyenne annuelle) ; valeur limite 125 µg/m³ (moyenne journalière) ; seuil d'information 300 µg/m³ (moyenne horaire). 18,5 m³ d'air barbotés pendant 7 jours dans H2O2 (en excès) : H2O2 + SO2 + 2H2O → 2H3O+ + SO4^2− ; titrage par la soude cb = 1,0×10^−2 mol/L, VE = 4,0 mL.

### Fiche `les-pluies-acides-2__Q10__002`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur identifié (concentration ou surface de contact).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien avec la dégradation des bâtiments.

### Fiche `les-pluies-acides-2__Q10__003`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Cite la température (non étudiée).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien avec la dégradation des bâtiments.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `les-pluies-acides-2__Q10__004`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison de deux expériences ne différant que par un paramètre.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur identifié (concentration ou surface de contact).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien avec la dégradation des bâtiments.

### Fiche `les-pluies-acides-2__Q10__005`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison de deux expériences ne différant que par un paramètre.
    → à la place, l'élève commet cette erreur : Compare les expériences 1 et 3 (deux paramètres changent).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Cite la température (non étudiée).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien avec la dégradation des bâtiments.

### Fiche `les-pluies-acides-2__Q10__006`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison de deux expériences ne différant que par un paramètre.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien avec la dégradation des bâtiments.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q10__007`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison de deux expériences ne différant que par un paramètre.
    → à la place, l'élève commet cette erreur : Compare les expériences 1 et 3 (deux paramètres changent).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Cite la température (non étudiée).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Lien avec la dégradation des bâtiments.

### Fiche `les-pluies-acides-2__Q10__008`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur identifié (concentration ou surface de contact).
    → à la place, l'élève commet cette erreur : Cite la température (non étudiée).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien avec la dégradation des bâtiments.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `les-pluies-acides-2__Q10__009`
Question Q10 (0,75 pt) : Indiquer, à partir des trois expériences, un facteur qui influence la cinétique de dégradation des bâtiments.
Corrigé (pour toi seulement) : Expériences 1 et 2 : une concentration en acide plus grande diminue t1/2 (pluies plus acides : dégradation plus rapide). Expériences 2 et 3 : la surface de contact (poudre ou morceaux) influe aussi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison de deux expériences ne différant que par un paramètre.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur identifié (concentration ou surface de contact).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Lien avec la dégradation des bâtiments.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.
