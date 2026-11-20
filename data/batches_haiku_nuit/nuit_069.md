# Lot 069 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_069.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `la-face-cachee-de-la-lune__Q4__012`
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
    → à la place, l'élève commet cette erreur : Dit que la Lune ne tourne pas sur elle-même.

### Fiche `la-face-cachee-de-la-lune__Q4__013`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dT-L en mètres.
    → à la place, l'élève commet cette erreur : Distance laissée en km.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.
    → à la place, l'élève commet cette erreur : Dit que la Lune ne tourne pas sur elle-même.

### Fiche `la-face-cachee-de-la-lune__Q4__014`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : dT-L en mètres.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.
    → à la place, l'élève commet cette erreur : Dit que la Lune ne tourne pas sur elle-même.

### Fiche `la-face-cachee-de-la-lune__Q4__015`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dT-L en mètres.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.

### Fiche `la-face-cachee-de-la-lune__Q4__016`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dT-L en mètres.
    → à la place, l'élève commet cette erreur : Distance laissée en km.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T ≈ 2,4×10^6 s ≈ 27,5 jours.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Périodes égales : rotation synchrone, même face.

### Fiche `la-face-cachee-de-la-lune__Q4__017`
Question Q4 (0,75 pt) : Calculer T. Sachant que la Lune tourne sur elle-même en environ 28 jours, expliquer pourquoi on ne voit qu'une face de la Lune.
Corrigé (pour toi seulement) : T = 2π√((3,844×10^8)³/(6,67×10^−11×5,97×10^24)) ≈ 2,37×10^6 s ≈ 27,5 jours ≈ 28 jours : révolution et rotation propre ont la même durée (rotation synchrone), la Lune présente toujours la même face.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : dT-L en mètres.
    → à la place, l'élève commet cette erreur : Distance laissée en km.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T ≈ 2,4×10^6 s ≈ 27,5 jours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Périodes égales : rotation synchrone, même face.
    → à la place, l'élève commet cette erreur : Dit que la Lune ne tourne pas sur elle-même.

### Fiche `la-face-cachee-de-la-lune__Q5__002`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-face-cachee-de-la-lune__Q5__003`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ entre 0,10 m et 1,0 m.
    → à la place, l'élève commet cette erreur : Oublie la conversion MHz → Hz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Annonce l'infrarouge.

### Fiche `la-face-cachee-de-la-lune__Q5__004`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ entre 0,10 m et 1,0 m.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `la-face-cachee-de-la-lune__Q5__005`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Annonce l'infrarouge.

### Fiche `la-face-cachee-de-la-lune__Q5__006`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine des micro-ondes.

### Fiche `la-face-cachee-de-la-lune__Q5__007`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.

### Fiche `la-face-cachee-de-la-lune__Q5__008`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ entre 0,10 m et 1,0 m.
    → à la place, l'élève commet cette erreur : Oublie la conversion MHz → Hz.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Annonce l'infrarouge.

### Fiche `la-face-cachee-de-la-lune__Q5__009`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.

### Fiche `la-face-cachee-de-la-lune__Q5__010`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ entre 0,10 m et 1,0 m.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Annonce l'infrarouge.

### Fiche `la-face-cachee-de-la-lune__Q5__011`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Annonce l'infrarouge.

### Fiche `la-face-cachee-de-la-lune__Q5__012`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Annonce l'infrarouge.

### Fiche `la-face-cachee-de-la-lune__Q5__013`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Annonce l'infrarouge.

### Fiche `la-face-cachee-de-la-lune__Q5__014`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ entre 0,10 m et 1,0 m.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `la-face-cachee-de-la-lune__Q5__015`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine des micro-ondes.

### Fiche `la-face-cachee-de-la-lune__Q5__016`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : λ entre 0,10 m et 1,0 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Domaine des micro-ondes.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `la-face-cachee-de-la-lune__Q5__017`
Question Q5 (0,5 pt) : Déterminer les longueurs d'onde des signaux UHF (300 à 3 000 MHz) et leur domaine spectral.
Corrigé (pour toi seulement) : λ = c/f : 1,00 m pour 300 MHz et 0,100 m pour 3 000 MHz : micro-ondes.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : λ entre 0,10 m et 1,0 m.
    → à la place, l'élève commet cette erreur : Oublie la conversion MHz → Hz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Domaine des micro-ondes.

### Fiche `la-face-cachee-de-la-lune__Q6__002`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 1,7 s, avec un commentaire.
    → à la place, l'élève commet cette erreur : Distances en km sans conversion.

### Fiche `la-face-cachee-de-la-lune__Q6__003`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q6__004`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Trajet par le relais : somme des deux distances.
    → à la place, l'élève commet cette erreur : Utilise la distance Terre–Lune seule (1,28 s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 1,7 s, avec un commentaire.
    → à la place, l'élève commet cette erreur : Distances en km sans conversion.

### Fiche `la-face-cachee-de-la-lune__Q6__005`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Trajet par le relais : somme des deux distances.
    → à la place, l'élève commet cette erreur : Utilise la distance Terre–Lune seule (1,28 s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 1,7 s, avec un commentaire.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `la-face-cachee-de-la-lune__Q6__006`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q6__007`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Trajet par le relais : somme des deux distances.
    → à la place, l'élève commet cette erreur : Utilise la distance Terre–Lune seule (1,28 s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q6__008`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Trajet par le relais : somme des deux distances.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q6__009`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q6__010`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q6__011`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Trajet par le relais : somme des deux distances.
    → à la place, l'élève commet cette erreur : Utilise la distance Terre–Lune seule (1,28 s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 1,7 s, avec un commentaire.
    → à la place, l'élève commet cette erreur : Distances en km sans conversion.

### Fiche `la-face-cachee-de-la-lune__Q6__012`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 1,7 s, avec un commentaire.
    → à la place, l'élève commet cette erreur : Distances en km sans conversion.

### Fiche `la-face-cachee-de-la-lune__Q6__013`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q6__014`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q6__015`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Trajet par le relais : somme des deux distances.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 1,7 s, avec un commentaire.

### Fiche `la-face-cachee-de-la-lune__Q6__016`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 1,7 s, avec un commentaire.
    → à la place, l'élève commet cette erreur : Distances en km sans conversion.

### Fiche `la-face-cachee-de-la-lune__Q6__017`
Question Q6 (0,5 pt) : Estimer la durée nécessaire pour que l'information émise sur Terre parvienne à Chang'e 6. Commenter.
Corrigé (pour toi seulement) : Trajet Terre → Queqiao → Chang'e 6 : Δt = (449 600 + 65 000)×10^3/3,00×10^8 ≈ 1,72 s : pas en temps réel, mais décalage court.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Trajet par le relais : somme des deux distances.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt ≈ 1,7 s, avec un commentaire.
    → à la place, l'élève commet cette erreur : Distances en km sans conversion.

### Fiche `la-face-cachee-de-la-lune__Q7__002`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Répond β−.

### Fiche `la-face-cachee-de-la-lune__Q7__003`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Particule émise e(0,−1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `la-face-cachee-de-la-lune__Q7__004`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Réactifs et produits inversés.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `la-face-cachee-de-la-lune__Q7__005`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec He(4,2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `la-face-cachee-de-la-lune__Q7__006`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Particule émise e(0,−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `la-face-cachee-de-la-lune__Q7__007`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Particule émise e(0,−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `la-face-cachee-de-la-lune__Q7__008`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec He(4,2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `la-face-cachee-de-la-lune__Q7__009`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Répond β−.

### Fiche `la-face-cachee-de-la-lune__Q7__010`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Mauvaise espèce ou mauvaise particule dans l'équation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Répond β−.

### Fiche `la-face-cachee-de-la-lune__Q7__011`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec He(4,2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Radioactivité α.
    → à la place, l'élève commet cette erreur : Répond β−.

### Fiche `la-face-cachee-de-la-lune__Q7__012`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation équilibrée avec He(4,2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.

### Fiche `la-face-cachee-de-la-lune__Q7__013`
Question Q7 (0,5 pt) : Écrire l'équation de désintégration du radium 226 en radon 222 ; en déduire le type de radioactivité.
Corrigé (pour toi seulement) : Ra(226,88) → Rn(222,86) + He(4,2) (conservation de A et Z) : radioactivité α.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation équilibrée avec He(4,2).
    → à la place, l'élève commet cette erreur : Particule émise e(0,−1).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Radioactivité α.
