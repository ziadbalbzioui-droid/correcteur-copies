# Lot 107 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_107.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le satellite TESS
Contexte et données : Système TOI 270 : étoile E et exoplanètes 1 et 2 en orbites circulaires uniformes. G = 6,67×10^−11 SI ; petits angles : sin α ≈ tan α ≈ α. Données : R1 = 6,77×10^6 km ; R2 = 1,08×10^7 km ; T2 = 11,4 jours ; rE = 2,63×10^5 km ; ME = 7,68×10^29 kg. Référentiel centré sur E, galiléen ; repère de Frenet (P, uT, uN), uN dirigé vers E. Transit de l'exoplanète 1 : ΔPlum = (r1/rE)² ; lecture sur la figure 3 : ΔPlum ≈ 0,004 ; le transit (angle α balayé) dure environ 0,8 h ; figure 2 : sin α = (r1 + rE)/R1.

### Fiche `le-satellite-tess__Q3__008`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = 2πR2/T2.
    → à la place, l'élève commet cette erreur : v2 = πR2/T2 (oubli du 2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q3__009`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de v2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q3__010`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise au carré et isolement de ME.
    → à la place, l'élève commet cette erreur : Oublie d'élever 2π au carré.

### Fiche `le-satellite-tess__Q3__011`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q3__012`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise au carré et isolement de ME.
    → à la place, l'élève commet cette erreur : Oublie d'élever 2π au carré.

### Fiche `le-satellite-tess__Q3__013`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = 2πR2/T2.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de v2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise au carré et isolement de ME.
    → à la place, l'élève commet cette erreur : Oublie d'élever 2π au carré.

### Fiche `le-satellite-tess__Q3__014`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = 2πR2/T2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q3__015`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise au carré et isolement de ME.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.

### Fiche `le-satellite-tess__Q3__016`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v2 = 2πR2/T2.
    → à la place, l'élève commet cette erreur : v2 = πR2/T2 (oubli du 2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité des deux expressions de v2.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Mise au carré et isolement de ME.
    → à la place, l'élève commet cette erreur : Oublie d'élever 2π au carré.

### Fiche `le-satellite-tess__Q3__017`
Question Q3 (0,75 pt) : Établir que ME = 4π²·R2³/(G·T2²).
Corrigé (pour toi seulement) : Mouvement uniforme : v2 = 2π·R2/T2. Égalité avec √(G·ME/R2), puis élévation au carré : 4π²R2²/T2² = G·ME/R2 ⇒ ME = 4π²R2³/(G·T2²).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v2 = 2πR2/T2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité des deux expressions de v2.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Mise au carré et isolement de ME.

### Fiche `le-satellite-tess__Q4__002`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-satellite-tess__Q4__003`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-satellite-tess__Q4__004`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-satellite-tess__Q4__005`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R2 en m et T2 en s.
    → à la place, l'élève commet cette erreur : Garde R2 en km.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-satellite-tess__Q4__006`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R2 en m et T2 en s.
    → à la place, l'élève commet cette erreur : Garde R2 en km.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ME ≈ 7,7×10^29 kg, comparée au tableau.

### Fiche `le-satellite-tess__Q4__007`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-satellite-tess__Q4__008`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `le-satellite-tess__Q4__009`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ME ≈ 7,7×10^29 kg, comparée au tableau.

### Fiche `le-satellite-tess__Q4__010`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R2 en m et T2 en s.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ME ≈ 7,7×10^29 kg, comparée au tableau.

### Fiche `le-satellite-tess__Q4__011`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-satellite-tess__Q4__012`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.

### Fiche `le-satellite-tess__Q4__013`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-satellite-tess__Q4__014`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-satellite-tess__Q4__015`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ME ≈ 7,7×10^29 kg, comparée au tableau.

### Fiche `le-satellite-tess__Q4__016`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ME ≈ 7,7×10^29 kg, comparée au tableau.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-satellite-tess__Q4__017`
Question Q4 (0,5 pt) : Vérifier que ME calculée est voisine de la valeur du tableau.
Corrigé (pour toi seulement) : ME = 4π²×(1,08×10^10 m)³/(6,67×10^−11×(11,4×24×3600 s)²) ≈ 7,69×10^29 kg ≈ 7,68×10^29 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : R2 en m et T2 en s.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ME ≈ 7,7×10^29 kg, comparée au tableau.

### Fiche `le-satellite-tess__Q5__002`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T²/R³ identique pour les deux exoplanètes.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = T2·(R1/R2)^(3/2).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5,7 jours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-satellite-tess__Q5__003`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T²/R³ identique pour les deux exoplanètes.
    → à la place, l'élève commet cette erreur : Utilise T/R = constante.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = T2·(R1/R2)^(3/2).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__004`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = T2·(R1/R2)^(3/2).
    → à la place, l'élève commet cette erreur : Rapport des rayons inversé (T1 ≈ 23 jours).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5,7 jours.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-satellite-tess__Q5__005`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T²/R³ identique pour les deux exoplanètes.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = T2·(R1/R2)^(3/2).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__006`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__007`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__008`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T²/R³ identique pour les deux exoplanètes.
    → à la place, l'élève commet cette erreur : Utilise T/R = constante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5,7 jours.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `le-satellite-tess__Q5__009`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 = T2·(R1/R2)^(3/2).
    → à la place, l'élève commet cette erreur : Rapport des rayons inversé (T1 ≈ 23 jours).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5,7 jours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-satellite-tess__Q5__010`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5,7 jours.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `le-satellite-tess__Q5__011`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__012`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T²/R³ identique pour les deux exoplanètes.
    → à la place, l'élève commet cette erreur : Utilise T/R = constante.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T1 ≈ 5,7 jours.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `le-satellite-tess__Q5__013`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__014`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T²/R³ identique pour les deux exoplanètes.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__015`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__016`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q5__017`
Question Q5 (0,75 pt) : Avec la troisième loi de Kepler et R1, R2, T2, déterminer T1 en jours.
Corrigé (pour toi seulement) : T1²/R1³ = T2²/R2³ ⇒ T1 = T2·√(R1³/R2³) = 11,4×√((6,77×10^6)³/(1,08×10^7)³) ≈ 5,66 jours.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T²/R³ identique pour les deux exoplanètes.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 = T2·(R1/R2)^(3/2).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T1 ≈ 5,7 jours.

### Fiche `le-satellite-tess__Q6__002`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
    → à la place, l'élève commet cette erreur : Affirmation sans lien avec la relation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Conclut que ΔPlum diminue.

### Fiche `le-satellite-tess__Q6__003`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
    → à la place, l'élève commet cette erreur : Affirmation sans lien avec la relation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-satellite-tess__Q6__004`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
    → à la place, l'élève commet cette erreur : Affirmation sans lien avec la relation.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Conclut que ΔPlum diminue.

### Fiche `le-satellite-tess__Q6__005`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Appui sur la relation (r1 au numérateur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus grande exoplanète ⇒ ΔPlum plus grande.

### Fiche `le-satellite-tess__Q6__006`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.

### Fiche `le-satellite-tess__Q6__007`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Appui sur la relation (r1 au numérateur).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Plus grande exoplanète ⇒ ΔPlum plus grande.

### Fiche `le-satellite-tess__Q6__008`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Appui sur la relation (r1 au numérateur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Conclut que ΔPlum diminue.

### Fiche `le-satellite-tess__Q6__009`
Question Q6 (0,5 pt) : Indiquer qualitativement l'influence de la taille de l'exoplanète sur ΔPlum.
Corrigé (pour toi seulement) : ΔPlum = (r1/rE)² : plus l'exoplanète est grande, plus la diminution de puissance lumineuse est grande.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Appui sur la relation (r1 au numérateur).
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Plus grande exoplanète ⇒ ΔPlum plus grande.
    → à la place, l'élève commet cette erreur : Conclut que ΔPlum diminue.
