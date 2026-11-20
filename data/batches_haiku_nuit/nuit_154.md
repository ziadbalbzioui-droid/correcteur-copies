# Lot 154 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_154.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `securite-acoustique__Q1__006`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I1 ≈ 40 W/m².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W/m².
    → à la place, l'élève commet cette erreur : Unité en dB.

### Fiche `securite-acoustique__Q1__007`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I1 ≈ 40 W/m².
    → à la place, l'élève commet cette erreur : Oublie le 4π.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².

### Fiche `securite-acoustique__Q1__008`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I1 ≈ 40 W/m².
    → à la place, l'élève commet cette erreur : Oublie le 4π.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W/m².
    → à la place, l'élève commet cette erreur : Unité en dB.

### Fiche `securite-acoustique__Q1__009`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I1 ≈ 40 W/m².
    → à la place, l'élève commet cette erreur : Oublie le 4π.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W/m².
    → à la place, l'élève commet cette erreur : Conversion oubliée (km/m, min/s, kWh/J, eV/J, mL/L…).

### Fiche `securite-acoustique__Q1__010`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I1 ≈ 40 W/m².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W/m².

### Fiche `securite-acoustique__Q1__011`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I1 ≈ 40 W/m².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².

### Fiche `securite-acoustique__Q1__012`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I1 ≈ 40 W/m².
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W/m².
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `securite-acoustique__Q1__013`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I1 ≈ 40 W/m².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W/m².

### Fiche `securite-acoustique__Q1__014`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I1 ≈ 40 W/m².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².

### Fiche `securite-acoustique__Q1__015`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I1 ≈ 40 W/m².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité W/m².
    → à la place, l'élève commet cette erreur : Unité en dB.

### Fiche `securite-acoustique__Q1__016`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : I1 ≈ 40 W/m².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².

### Fiche `securite-acoustique__Q1__017`
Question Q1 (0,5 pt) : Calculer l'intensité sonore I1 à d1 = 1,00 m du canon.
Corrigé (pour toi seulement) : I1 = P/(4π·d1²) = 503/(4π×1,00²) ≈ 40,0 W/m².
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : I1 ≈ 40 W/m².
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité W/m².

### Fiche `securite-acoustique__Q2__002`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 136 dB.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `securite-acoustique__Q2__003`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Utilise ln.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 136 dB.

### Fiche `securite-acoustique__Q2__004`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 136 dB.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `securite-acoustique__Q2__005`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Utilise ln.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 136 dB.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `securite-acoustique__Q2__006`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Utilise ln.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 136 dB.

### Fiche `securite-acoustique__Q2__007`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 136 dB.

### Fiche `securite-acoustique__Q2__008`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Utilise ln.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 136 dB.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `securite-acoustique__Q2__009`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 136 dB.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `securite-acoustique__Q2__010`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Utilise ln.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 136 dB.

### Fiche `securite-acoustique__Q2__011`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L = 10·log(I/I0).
    → à la place, l'élève commet cette erreur : Utilise ln.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 136 dB.

### Fiche `securite-acoustique__Q2__012`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 136 dB.

### Fiche `securite-acoustique__Q2__013`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 136 dB.
    → à la place, l'élève commet cette erreur : Oublie le facteur 10.

### Fiche `securite-acoustique__Q2__014`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L = 10·log(I/I0).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 136 dB.

### Fiche `securite-acoustique__Q2__015`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 136 dB.

### Fiche `securite-acoustique__Q2__016`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 136 dB.

### Fiche `securite-acoustique__Q2__017`
Question Q2 (0,5 pt) : Montrer que L1 = 136 dB.
Corrigé (pour toi seulement) : L1 = 10·log(40,0/1,0×10^−12) ≈ 136 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L = 10·log(I/I0).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 136 dB.

### Fiche `securite-acoustique__Q3__002`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
    → à la place, l'élève commet cette erreur : Utilise la colonne « exposition quotidienne 8 h ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `securite-acoustique__Q3__003`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conseils correspondants (PICB, information, audiogramme).

### Fiche `securite-acoustique__Q3__004`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).

### Fiche `securite-acoustique__Q3__005`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
    → à la place, l'élève commet cette erreur : Utilise la colonne « exposition quotidienne 8 h ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `securite-acoustique__Q3__006`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conseils correspondants (PICB, information, audiogramme).

### Fiche `securite-acoustique__Q3__007`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bonne ligne du tableau (bruits courts, 135–137 dB).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conseils correspondants (PICB, information, audiogramme).

### Fiche `securite-acoustique__Q3__008`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bonne ligne du tableau (bruits courts, 135–137 dB).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conseils correspondants (PICB, information, audiogramme).

### Fiche `securite-acoustique__Q3__009`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bonne ligne du tableau (bruits courts, 135–137 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Recommande l'arrêt immédiat de toute activité.

### Fiche `securite-acoustique__Q3__010`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
    → à la place, l'élève commet cette erreur : Utilise la colonne « exposition quotidienne 8 h ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `securite-acoustique__Q3__011`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bonne ligne du tableau (bruits courts, 135–137 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Recommande l'arrêt immédiat de toute activité.

### Fiche `securite-acoustique__Q3__012`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bonne ligne du tableau (bruits courts, 135–137 dB).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conseils correspondants (PICB, information, audiogramme).

### Fiche `securite-acoustique__Q3__013`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
    → à la place, l'élève commet cette erreur : Utilise la colonne « exposition quotidienne 8 h ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `securite-acoustique__Q3__014`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bonne ligne du tableau (bruits courts, 135–137 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Recommande l'arrêt immédiat de toute activité.

### Fiche `securite-acoustique__Q3__015`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bonne ligne du tableau (bruits courts, 135–137 dB).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conseils correspondants (PICB, information, audiogramme).

### Fiche `securite-acoustique__Q3__016`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bonne ligne du tableau (bruits courts, 135–137 dB).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Recommande l'arrêt immédiat de toute activité.

### Fiche `securite-acoustique__Q3__017`
Question Q3 (0,5 pt) : À l'aide du document 1, indiquer les conseils à donner à un travailleur exposé dans un rayon d'un mètre autour du canon.
Corrigé (pour toi seulement) : Bruits courts entre 135 et 137 dB : utiliser les protections individuelles (PICB) mises à disposition, s'informer sur les risques, faire un examen audiométrique préventif.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bonne ligne du tableau (bruits courts, 135–137 dB).
    → à la place, l'élève commet cette erreur : Utilise la colonne « exposition quotidienne 8 h ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conseils correspondants (PICB, information, audiogramme).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `securite-acoustique__Q4__002`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L2 = L1 − 20·log(d2/d1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 75 dB.

### Fiche `securite-acoustique__Q4__003`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.

### Fiche `securite-acoustique__Q4__004`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : d2 ≈ 1,14×10^3 m (échelle utilisée).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
    → à la place, l'élève commet cette erreur : Utilise 10·log au lieu de 20·log.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `securite-acoustique__Q4__005`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L2 = L1 − 20·log(d2/d1).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : L2 ≈ 75 dB.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `securite-acoustique__Q4__006`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Application de L2 = L1 − 20·log(d2/d1).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 75 dB.

### Fiche `securite-acoustique__Q4__007`
Question Q4 (0,75 pt) : À l'aide du plan, déterminer d2 et en déduire le niveau L2 d'une détonation entendue à l'habitation.
Corrigé (pour toi seulement) : d2 = 11,4×100 = 1,14×10^3 m. L2 = 136 − 20·log(1,14×10^3/1,00) ≈ 75 dB.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : d2 ≈ 1,14×10^3 m (échelle utilisée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Application de L2 = L1 − 20·log(d2/d1).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : L2 ≈ 75 dB.
