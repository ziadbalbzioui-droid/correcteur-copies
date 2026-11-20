# Lot 068 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_068.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-face-cachee-de-la-lune__Q10__010`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q10__011`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q10__012`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q10__013`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie du radon comparable à une semaine.
    → à la place, l'élève commet cette erreur : Dit qu'il faut une demi-vie très longue pour que le traceur dure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec les demi-vies trop longues de Ra et U.
    → à la place, l'élève commet cette erreur : Ne compare pas aux autres noyaux.

### Fiche `la-face-cachee-de-la-lune__Q10__014`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q10__015`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-vie du radon comparable à une semaine.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q10__016`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie du radon comparable à une semaine.
    → à la place, l'élève commet cette erreur : Dit qu'il faut une demi-vie très longue pour que le traceur dure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec les demi-vies trop longues de Ra et U.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `la-face-cachee-de-la-lune__Q10__017`
Question Q10 (0,5 pt) : Justifier pourquoi le radon 222 est un traceur adapté à l'étude du dégazage lunaire sur une semaine.
Corrigé (pour toi seulement) : Demi-vie de 4 jours, de l'ordre de la durée d'étude (une semaine ≈ 2 demi-vies) : on observe son évolution ; le radium (1 600 ans) et l'uranium (4,5 Ga) ont des demi-vies bien trop longues.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Demi-vie du radon comparable à une semaine.
    → à la place, l'élève commet cette erreur : Dit qu'il faut une demi-vie très longue pour que le traceur dure.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec les demi-vies trop longues de Ra et U.

### Fiche `la-face-cachee-de-la-lune__Q2__002`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN.
    → à la place, l'élève commet cette erreur : Écrit uT.

### Fiche `la-face-cachee-de-la-lune__Q2__003`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Ajoute le rayon de la Lune à la distance.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__004`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·MT·ML/dT-L².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__005`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Ajoute le rayon de la Lune à la distance.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN.
    → à la place, l'élève commet cette erreur : Écrit uT.

### Fiche `la-face-cachee-de-la-lune__Q2__006`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·MT·ML/dT-L².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__007`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Ajoute le rayon de la Lune à la distance.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `la-face-cachee-de-la-lune__Q2__008`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·MT·ML/dT-L².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `la-face-cachee-de-la-lune__Q2__009`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·MT·ML/dT-L².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN.
    → à la place, l'élève commet cette erreur : Écrit uT.

### Fiche `la-face-cachee-de-la-lune__Q2__010`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Norme G·MT·ML/dT-L².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__011`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Ajoute le rayon de la Lune à la distance.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `la-face-cachee-de-la-lune__Q2__012`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__013`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Ajoute le rayon de la Lune à la distance.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__014`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Ajoute le rayon de la Lune à la distance.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__015`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Ajoute le rayon de la Lune à la distance.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__016`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q2__017`
Question Q2 (0,5 pt) : Donner l'expression vectorielle, dans le repère de Frenet, de la force subie par la Lune.
Corrigé (pour toi seulement) : F(T/L) = G·MT·ML/dT-L² · uN.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Norme G·MT·ML/dT-L².
    → à la place, l'élève commet cette erreur : Ajoute le rayon de la Lune à la distance.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Sens +uN.

### Fiche `la-face-cachee-de-la-lune__Q3__002`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(G·MT/dT-L).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T = 2π·dT-L/v, d'où l'expression demandée.

### Fiche `la-face-cachee-de-la-lune__Q3__003`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(G·MT/dT-L).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Écrit T = v/(2πd).

### Fiche `la-face-cachee-de-la-lune__Q3__004`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Écrit T = v/(2πd).

### Fiche `la-face-cachee-de-la-lune__Q3__005`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton et identification dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Fait apparaître ML dans la vitesse.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T = 2π·dT-L/v, d'où l'expression demandée.

### Fiche `la-face-cachee-de-la-lune__Q3__006`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton et identification dans Frenet.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(G·MT/dT-L).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-face-cachee-de-la-lune__Q3__007`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.

### Fiche `la-face-cachee-de-la-lune__Q3__008`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Fait apparaître ML dans la vitesse.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Écrit T = v/(2πd).

### Fiche `la-face-cachee-de-la-lune__Q3__009`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton et identification dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T = 2π·dT-L/v, d'où l'expression demandée.

### Fiche `la-face-cachee-de-la-lune__Q3__010`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v = √(G·MT/dT-L).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Écrit T = v/(2πd).

### Fiche `la-face-cachee-de-la-lune__Q3__011`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Fait apparaître ML dans la vitesse.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-face-cachee-de-la-lune__Q3__012`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Fait apparaître ML dans la vitesse.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T = 2π·dT-L/v, d'où l'expression demandée.

### Fiche `la-face-cachee-de-la-lune__Q3__013`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T = 2π·dT-L/v, d'où l'expression demandée.

### Fiche `la-face-cachee-de-la-lune__Q3__014`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Fait apparaître ML dans la vitesse.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `la-face-cachee-de-la-lune__Q3__015`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 2e loi de Newton et identification dans Frenet.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Fait apparaître ML dans la vitesse.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `la-face-cachee-de-la-lune__Q3__016`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton et identification dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Fait apparaître ML dans la vitesse.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T = 2π·dT-L/v, d'où l'expression demandée.

### Fiche `la-face-cachee-de-la-lune__Q3__017`
Question Q3 (0,75 pt) : Déduire de la deuxième loi de Newton que T = 2π·√(dT-L³/(G·MT)).
Corrigé (pour toi seulement) : ML·a = F ⇒ a = G·MT/d² · uN ; dans Frenet, v²/d = G·MT/d² ⇒ v = √(G·MT/d) (mouvement uniforme). T = 2πd/v = 2π√(d³/(G·MT)).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2e loi de Newton et identification dans Frenet.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v = √(G·MT/dT-L).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T = 2π·dT-L/v, d'où l'expression demandée.
    → à la place, l'élève commet cette erreur : Écrit T = v/(2πd).

### Fiche `la-face-cachee-de-la-lune__Q4__002`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dT-L en mètres.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-face-cachee-de-la-lune__Q4__003`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dT-L en mètres.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Périodes égales : rotation synchrone, même face.

### Fiche `la-face-cachee-de-la-lune__Q4__004`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dT-L en mètres.
    → à la place, l'élève commet cette erreur : Distance laissée en km.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `la-face-cachee-de-la-lune__Q4__005`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dT-L en mètres.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Périodes égales : rotation synchrone, même face.

### Fiche `la-face-cachee-de-la-lune__Q4__006`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dT-L en mètres.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T ≈ 2,4×10^6 s ≈ 27,5 jours.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Périodes égales : rotation synchrone, même face.

### Fiche `la-face-cachee-de-la-lune__Q4__007`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dT-L en mètres.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T ≈ 2,4×10^6 s ≈ 27,5 jours.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.
    → à la place, l'élève commet cette erreur : Dit que la Lune ne tourne pas sur elle-même.

### Fiche `la-face-cachee-de-la-lune__Q4__008`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dT-L en mètres.
    → à la place, l'élève commet cette erreur : Distance laissée en km.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-face-cachee-de-la-lune__Q4__009`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dT-L en mètres.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T ≈ 2,4×10^6 s ≈ 27,5 jours.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Périodes égales : rotation synchrone, même face.

### Fiche `la-face-cachee-de-la-lune__Q4__010`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dT-L en mètres.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T ≈ 2,4×10^6 s ≈ 27,5 jours.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Périodes égales : rotation synchrone, même face.

### Fiche `la-face-cachee-de-la-lune__Q4__011`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dT-L en mètres.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.
