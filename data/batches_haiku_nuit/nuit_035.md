# Lot 035 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_035.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Eau de Quinton
Contexte et données : Conductivités molaires ioniques (S·m²/mol) : Cl− 7,63×10^−3 ; Ag+ 6,19×10^−3 ; NO3− 7,14×10^−3 ; Na+ 5,01×10^−3. M(Cl) = 35,5 g/mol ; eau de mer bretonne : 19,4 g/L d'ions chlorure ; sang : 100 à 110 mmol/L ; isotonique si [Cl−] est dans cet intervalle. Eau de Quinton isotonique = eau commerciale (hypertonique, assimilée à l'eau de mer) diluée 5 fois. Titrage : V1 = 10,0 mL d'eau hypertonique + 200 mL d'eau, titrés par le nitrate d'argent C2 = 3,00×10^−1 mol/L ; précipité AgCl. Simulation Python (figure 2) : A diminue puis devient nulle après l'équivalence ; B nulle jusqu'à l'équivalence puis croît ; C croît en permanence ; D constante. Ligne 15 : V_E = … Figure A1 : la conductivité diminue puis augmente, équivalence à VE = 18,0 mL. u(C) = C·√((u(V1)/V1)² + (u(VE)/VE)² + (u(C2)/C2)²), avec u(VE) = 0,5 mL, u(V1) = 0,02 mL, u(C2) = 2×10^−3 mol/L.

### Fiche `eau-de-quinton__Q1__008`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `eau-de-quinton__Q1__009`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 20,0 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q1__010`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q1__011`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.

### Fiche `eau-de-quinton__Q1__012`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q1__013`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.

### Fiche `eau-de-quinton__Q1__014`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 20,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.
    → à la place, l'élève commet cette erreur : Utilise une éprouvette graduée.

### Fiche `eau-de-quinton__Q1__015`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.

### Fiche `eau-de-quinton__Q1__016`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V0 = 20,0 mL.
    → à la place, l'élève commet cette erreur : Prélève 5 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `eau-de-quinton__Q1__017`
Question Q1 (0,5 pt) : Proposer un protocole pour préparer 100,0 mL d'eau de Quinton isotonique (dilution par 5), en précisant la verrerie.
Corrigé (pour toi seulement) : V0 = 100,0/5 = 20,0 mL prélevés à la pipette jaugée de 20,0 mL, versés dans une fiole jaugée de 100,0 mL ; compléter avec de l'eau distillée jusqu'au trait de jauge en agitant, homogénéiser.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : V0 = 20,0 mL.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pipette jaugée de 20,0 mL, fiole jaugée de 100,0 mL et étapes.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `eau-de-quinton__Q2__002`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `eau-de-quinton__Q2__003`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 ≈ 109 mmol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `eau-de-quinton__Q2__004`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 ≈ 109 mmol/L.
    → à la place, l'élève commet cette erreur : Compare des g/L à des mmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `eau-de-quinton__Q2__005`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `eau-de-quinton__Q2__006`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `eau-de-quinton__Q2__007`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `eau-de-quinton__Q2__008`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `eau-de-quinton__Q2__009`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dans l'intervalle : isotonique.

### Fiche `eau-de-quinton__Q2__010`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `eau-de-quinton__Q2__011`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dans l'intervalle : isotonique.

### Fiche `eau-de-quinton__Q2__012`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 ≈ 109 mmol/L.
    → à la place, l'élève commet cette erreur : Compare des g/L à des mmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dans l'intervalle : isotonique.

### Fiche `eau-de-quinton__Q2__013`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dans l'intervalle : isotonique.

### Fiche `eau-de-quinton__Q2__014`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 ≈ 109 mmol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `eau-de-quinton__Q2__015`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dans l'intervalle : isotonique.

### Fiche `eau-de-quinton__Q2__016`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C1 ≈ 109 mmol/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dans l'intervalle : isotonique.

### Fiche `eau-de-quinton__Q2__017`
Question Q2 (0,5 pt) : Vérifier le caractère isotonique de la solution préparée.
Corrigé (pour toi seulement) : C0 = 19,4/35,5 ≈ 0,546 mol/L ; C1 = C0/5 ≈ 0,109 mol/L = 109 mmol/L, dans [100 ; 110] : isotonique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C1 ≈ 109 mmol/L.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Dans l'intervalle : isotonique.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `eau-de-quinton__Q3__002`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ag+ + Cl− → AgCl(s).
    → à la place, l'élève commet cette erreur : Fait apparaître les ions spectateurs Na+ et NO3− dans le produit.

### Fiche `eau-de-quinton__Q3__003`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__004`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__005`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ag+ + Cl− → AgCl(s).
    → à la place, l'élève commet cette erreur : Fait apparaître les ions spectateurs Na+ et NO3− dans le produit.

### Fiche `eau-de-quinton__Q3__006`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__007`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__008`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ag+ + Cl− → AgCl(s).
    → à la place, l'élève commet cette erreur : Fait apparaître les ions spectateurs Na+ et NO3− dans le produit.

### Fiche `eau-de-quinton__Q3__009`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ag+ + Cl− → AgCl(s).
    → à la place, l'élève commet cette erreur : Fait apparaître les ions spectateurs Na+ et NO3− dans le produit.

### Fiche `eau-de-quinton__Q3__010`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__011`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ag+ + Cl− → AgCl(s).
    → à la place, l'élève commet cette erreur : Fait apparaître les ions spectateurs Na+ et NO3− dans le produit.

### Fiche `eau-de-quinton__Q3__012`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__013`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__014`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__015`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__016`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q3__017`
Question Q3 (0,25 pt) : Écrire l'équation de la réaction du titrage.
Corrigé (pour toi seulement) : Ag+(aq) + Cl−(aq) → AgCl(s).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ag+ + Cl− → AgCl(s).

### Fiche `eau-de-quinton__Q4__002`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q4__003`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q4__004`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Cl− et B = Ag+ justifiés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q4__005`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = NO3− et D = Na+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse C et D.

### Fiche `eau-de-quinton__Q4__006`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Cl− et B = Ag+ justifiés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q4__007`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = NO3− et D = Na+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse C et D.

### Fiche `eau-de-quinton__Q4__008`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = Cl− et B = Ag+ justifiés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : C = NO3− et D = Na+ justifiés.

### Fiche `eau-de-quinton__Q4__009`
Question Q4 (0,5 pt) : Identifier, en justifiant, les espèces A, B, C et D (Na+, Cl−, NO3−, Ag+).
Corrigé (pour toi seulement) : A = Cl− (consommé, nul après l'équivalence) ; B = Ag+ (nul puis en excès après l'équivalence) ; C = NO3− (spectateur apporté en continu) ; D = Na+ (spectateur initial, constant).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = Cl− et B = Ag+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse A et B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = NO3− et D = Na+ justifiés.
    → à la place, l'élève commet cette erreur : Inverse C et D.
