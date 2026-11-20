# Lot 070 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_070.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : La face cachée de la Lune
Contexte et données : G = 6,67×10^−11 SI ; ML = 7,34×10^22 kg ; MT = 5,97×10^24 kg ; RL = 1,74×10^6 m ; dT-L = 384 400 km ; distance Terre–satellite relais Queqiao 2 : 449 600 km ; distance Queqiao 2–sonde Chang'e 6 : 65 000 km ; c = 3,00×10^8 m/s. Lune modélisée par un point L en orbite circulaire, référentiel géocentrique galiléen, interaction Terre–Lune seule. La Lune tourne sur elle-même en environ 28 jours. Bande UHF : 300 à 3 000 MHz ; micro-ondes : longueurs d'onde d'environ 1 mm à 1 m. Radon 222 (Rn, Z = 86) issu de U238 via le radium 226 (Ra, Z = 88). Demi-vies : U238 4,5 milliards d'années ; Ra226 1 600 ans ; Rn222 4 jours. Mesures de Chang'e 6 : activité du radon constante.

### Fiche `la-face-cachee-de-la-lune__Q7__014`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Particule émise e(0,−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `la-face-cachee-de-la-lune__Q7__015`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec He(4,2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `la-face-cachee-de-la-lune__Q7__016`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `la-face-cachee-de-la-lune__Q7__017`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Particule émise e(0,−1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Répond β−.

### Fiche `la-face-cachee-de-la-lune__Q8__002`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initiaux désintégrés.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie ».

### Fiche `la-face-cachee-de-la-lune__Q8__003`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initiaux désintégrés.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `la-face-cachee-de-la-lune__Q8__004`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__005`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__006`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__007`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__008`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__009`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__010`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__011`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__012`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__013`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initiaux désintégrés.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie ».

### Fiche `la-face-cachee-de-la-lune__Q8__014`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__015`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initiaux désintégrés.
    → à la place, l'élève commet cette erreur : « Moitié de la durée de vie ».

### Fiche `la-face-cachee-de-la-lune__Q8__016`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moitié des noyaux initiaux désintégrés.

### Fiche `la-face-cachee-de-la-lune__Q8__017`
Question Q8 (0,25 pt) : Définir la demi-vie d'un noyau radioactif.
Corrigé (pour toi seulement) : Durée nécessaire pour que la moitié des noyaux radioactifs initialement présents se soient désintégrés.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Moitié des noyaux initiaux désintégrés.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

---
## Exercice : La lessive de cendre
Contexte et données : Couples H2CO3/HCO3− ; HCO3−/CO3^2− ; H3O+/H2O ; H2O/HO−. M(K2CO3) = 138,0 g/mol ; Ke = 1,0×10^−14, pKe = 14,0. Solution S : m = 3,0 g de K2CO3 dissous dans 100,0 mL (K2CO3 → 2K+ + CO3^2−) ; pH(S) = 11,8. Titrage : solution S0 de lessive diluée 10 fois (S1) ; V1 = 10,0 mL de S1 titrés par HCl à cA = 5,00×10^−3 mol/L ; équation support CO3^2− + 2H3O+ → H2CO3 + 2H2O ; Veq = 17,0 mL. Étiquette d'une lessive commerciale (5 kg de linge) : eau dure → entre 6,0×10^−3 et 1,0×10^−2 mol d'espèces basiques, soit 50 à 150 mL de lessive commerciale. L'eau est dure.

### Fiche `la-lessive-de-cendre__Q1__002`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce capable de capter un proton H+.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `la-lessive-de-cendre__Q1__003`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q1__004`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q1__005`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q1__006`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q1__007`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q1__008`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce capable de capter un proton H+.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `la-lessive-de-cendre__Q1__009`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce capable de capter un proton H+.
    → à la place, l'élève commet cette erreur : « Espèce qui cède un proton ».

### Fiche `la-lessive-de-cendre__Q1__010`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q1__011`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q1__012`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q1__013`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce capable de capter un proton H+.
    → à la place, l'élève commet cette erreur : « Espèce qui libère des ions HO− » (définition d'Arrhenius).

### Fiche `la-lessive-de-cendre__Q1__014`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce capable de capter un proton H+.
    → à la place, l'élève commet cette erreur : « Espèce qui libère des ions HO− » (définition d'Arrhenius).

### Fiche `la-lessive-de-cendre__Q1__015`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce capable de capter un proton H+.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `la-lessive-de-cendre__Q1__016`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce capable de capter un proton H+.
    → à la place, l'élève commet cette erreur : « Espèce qui cède un proton ».

### Fiche `la-lessive-de-cendre__Q1__017`
Question Q1 (0,25 pt) : Définir une espèce basique selon Brönsted.
Corrigé (pour toi seulement) : Espèce capable de capter un (ou plusieurs) proton(s) H+.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Espèce capable de capter un proton H+.

### Fiche `la-lessive-de-cendre__Q2__002`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `la-lessive-de-cendre__Q2__003`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.

### Fiche `la-lessive-de-cendre__Q2__004`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = m/(M·V) ≈ 0,22 mol/L.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.

### Fiche `la-lessive-de-cendre__Q2__005`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `la-lessive-de-cendre__Q2__006`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.

### Fiche `la-lessive-de-cendre__Q2__007`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = m/(M·V) ≈ 0,22 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.

### Fiche `la-lessive-de-cendre__Q2__008`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `la-lessive-de-cendre__Q2__009`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = m/(M·V) ≈ 0,22 mol/L.
    → à la place, l'élève commet cette erreur : V en mL (C = 2,2×10^−4 mol/L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
    → à la place, l'élève commet cette erreur : Multiplie par 2 (confusion avec K+).

### Fiche `la-lessive-de-cendre__Q2__010`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = m/(M·V) ≈ 0,22 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
    → à la place, l'élève commet cette erreur : Multiplie par 2 (confusion avec K+).

### Fiche `la-lessive-de-cendre__Q2__011`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.

### Fiche `la-lessive-de-cendre__Q2__012`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = m/(M·V) ≈ 0,22 mol/L.
    → à la place, l'élève commet cette erreur : V en mL (C = 2,2×10^−4 mol/L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
    → à la place, l'élève commet cette erreur : Multiplie par 2 (confusion avec K+).

### Fiche `la-lessive-de-cendre__Q2__013`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

### Fiche `la-lessive-de-cendre__Q2__014`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.

### Fiche `la-lessive-de-cendre__Q2__015`
Question Q2 (0,5 pt) : Calculer la concentration en ions carbonate dans la solution S.
Corrigé (pour toi seulement) : C = m/(M·V) = 3,0/(138,0×0,1000) ≈ 0,22 mol/L ; la dissolution donne un ion carbonate par K2CO3, donc [CO3^2−] = 0,22 mol/L.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = m/(M·V) ≈ 0,22 mol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Stœchiométrie de la dissolution : 1 CO3^2− par K2CO3.
