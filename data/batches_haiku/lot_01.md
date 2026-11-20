# Lot 01 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_01.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Au bonheur des hippocampes
Contexte et données : Aquarium fermé par un couvercle, parois et couvercle en plexiglas : H = 0,40 m ; L = 0,60 m ; P = 0,40 m ; épaisseur e = 8,0×10^−3 m ; λPMMA = 0,17 W·m^−1·°C^−1. Eau souhaitée à 26 °C (hippocampes : entre 24 et 28 °C) ; air ambiant constant à 20 °C. Φ = Δθ/Rth ; Rth = e/(ST·λ) ; conduction par les 4 parois latérales et le couvercle seulement (pas le fond). Puissance solaire absorbée PS ≈ 30 W, chauffage électrique coupé. Équation : m·c·dθ/dt + θ/Rth = θair/Rth + PS ; solution θ(t) = θ0·e^(−t/τ) + (θair + Rth·PS)·(1 − e^(−t/τ)), τ = m·c·Rth. Données : m = 100 kg ; c = 3 930 J·kg^−1·°C^−1 ; θ0 = 26 °C ; Rth = 0,046 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q1__001`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conduction, convection et rayonnement.
    → à la place, l'élève commet cette erreur : N'en cite que deux.

### Fiche `au-bonheur-des-hippocampes__Q2__001`
Question Q2 (0,5 pt) : Indiquer la température la plus basse que l'eau peut atteindre sans chauffage. Expliquer.
Corrigé (pour toi seulement) : Le transfert se fait du chaud (eau) vers le froid (air) jusqu'à l'équilibre thermique ; l'air restant à 20 °C, l'eau tend vers 20 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 20 °C.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert du chaud vers le froid jusqu'à l'équilibre thermique.

### Fiche `au-bonheur-des-hippocampes__Q3__000`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface : 4 parois latérales + couvercle, sans le fond.
    → à la place, l'élève commet cette erreur : Ne compte que le couvercle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ST = 1,04 m².
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rth ≈ 4,5×10^−2 °C/W.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `au-bonheur-des-hippocampes__Q3__001`
Question Q3 (0,75 pt) : Montrer que la résistance thermique totale Rth est proche de 4,6×10^−2 °C/W.
Corrigé (pour toi seulement) : ST = 2·L·H + 2·P·H + L·P = 2×0,60×0,40 + 2×0,40×0,40 + 0,60×0,40 = 1,04 m². Rth = e/(ST·λ) = 8,0×10^−3/(1,04×0,17) ≈ 4,5×10^−2 °C/W ≈ 4,6×10^−2.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface : 4 parois latérales + couvercle, sans le fond.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ST = 1,04 m².
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Rth ≈ 4,5×10^−2 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q4__000`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Puissance de chauffage = flux perdu (régime permanent).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pth = 6/0,046 ≈ 130 W.
    → à la place, l'élève commet cette erreur : Calcule Δθ × Rth.

### Fiche `au-bonheur-des-hippocampes__Q4__001`
Question Q4 (0,5 pt) : En déduire que la puissance de chauffage nécessaire vaut Pth = 130 W.
Corrigé (pour toi seulement) : Température constante : la puissance de chauffage compense les pertes : Pth = Φ = Δθ/Rth = (26 − 20)/4,6×10^−2 ≈ 130 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance de chauffage = flux perdu (régime permanent).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pth = 6/0,046 ≈ 130 W.

### Fiche `au-bonheur-des-hippocampes__Q5__000`
Question Q5 (0,5 pt) : Avec PS = 30 W seulement (chauffage éteint), indiquer qualitativement l'évolution de la température de l'eau.
Corrigé (pour toi seulement) : Il faudrait 130 W pour maintenir 26 °C ; avec 30 W, les pertes l'emportent : la température diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison 30 W < 130 W.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La température baisse.

### Fiche `au-bonheur-des-hippocampes__Q6__000`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PS reçue du Soleil (rayonnement).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.

### Fiche `au-bonheur-des-hippocampes__Q6__001`
Question Q6 (0,5 pt) : Lister les puissances thermiques échangées par le système avec son environnement : reçues ou perdues, et avec quel système.
Corrigé (pour toi seulement) : Puissance de rayonnement PS reçue du Soleil ; puissance thermique perdue (conduction à travers les parois) vers l'air ambiant.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PS reçue du Soleil (rayonnement).
    → à la place, l'élève commet cette erreur : Inverse reçu et perdu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance perdue vers l'air ambiant à travers les parois.
    → à la place, l'élève commet cette erreur : Inclut le chauffage électrique (pourtant coupé).

### Fiche `au-bonheur-des-hippocampes__Q7__000`
Question Q7 (0,5 pt) : Estimer la valeur du temps caractéristique τ.
Corrigé (pour toi seulement) : τ = m·c·Rth = 100×3 930×0,046 ≈ 1,8×10^4 s (≈ 5 h).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : τ ≈ 1,8×10^4.
    → à la place, l'élève commet cette erreur : Divise par Rth au lieu de multiplier.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unité s.

### Fiche `au-bonheur-des-hippocampes__Q8__000`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf ≈ 21 °C.
    → à la place, l'élève commet cette erreur : Répond θf = θ0 = 26 °C.

### Fiche `au-bonheur-des-hippocampes__Q8__001`
Question Q8 (0,5 pt) : Déterminer la température finale θf vers laquelle tend l'eau.
Corrigé (pour toi seulement) : t → ∞ : e^(−t/τ) → 0 ⇒ θf = θair + Rth·PS = 20 + 0,046×30 ≈ 21,4 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Limite de l'exponentielle nulle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θf ≈ 21 °C.

### Fiche `au-bonheur-des-hippocampes__Q9__000`
Question Q9 (0,75 pt) : Discuter la faisabilité d'utiliser uniquement le Soleil pour maintenir la température entre 24 et 28 °C dans la journée.
Corrigé (pour toi seulement) : θf ≈ 21,4 °C < 24 °C : la température finit par sortir de l'intervalle. Durée pour atteindre 24 °C : t = −τ·ln((24 − 21,4)/(26 − 21,4)) ≈ 1,0×10^4 s ≈ 2 h 50 : impossible de maintenir la température toute la journée avec le Soleil seul.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf < 24 °C : sortie de l'intervalle à terme.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Estimation de la durée avant 24 °C (≈ 3 h) ou argument utilisant τ.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Soleil seul insuffisant sur une journée.

### Fiche `au-bonheur-des-hippocampes__Q9__001`
Question Q9 (0,75 pt) : Discuter la faisabilité d'utiliser uniquement le Soleil pour maintenir la température entre 24 et 28 °C dans la journée.
Corrigé (pour toi seulement) : θf ≈ 21,4 °C < 24 °C : la température finit par sortir de l'intervalle. Durée pour atteindre 24 °C : t = −τ·ln((24 − 21,4)/(26 − 21,4)) ≈ 1,0×10^4 s ≈ 2 h 50 : impossible de maintenir la température toute la journée avec le Soleil seul.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θf < 24 °C : sortie de l'intervalle à terme.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Estimation de la durée avant 24 °C (≈ 3 h) ou argument utilisant τ.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Soleil seul insuffisant sur une journée.

---
## Exercice : Bilan thermique d'un avion en altitude de croisière
Contexte et données : Fuselage modélisé par un cylindre creux : L = 60 m ; r = 2,8 m ; V(air) = 1,4×10^3 m³ ; e = 0,30 m ; λ = 0,030 W·m^−1·K^−1 ; Tint = 20 °C ; Text = −53 °C ; capacité thermique de l'habitacle C = 1,9×10^6 J/K ; cair = 1,0×10^3 J·kg^−1·K^−1 ; ρair = 1,3 kg/m³ ; Rth = e/(2π·λ·r·L) ; ΔT = Rth·Φ. Transferts aux extrémités négligés, régime permanent. Les passagers fournissent Ppass = 14 kW à l'air de l'habitacle ; PCVC = puissance apportée par le dispositif de chauffage, ventilation et climatisation.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q1__000`
Question Q1 (0,5 pt) : Indiquer le sens du transfert thermique par conduction à travers le fuselage. Justifier.
Corrigé (pour toi seulement) : Du chaud vers le froid : de l'intérieur (20 °C) vers l'extérieur (−53 °C).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'intérieur vers l'extérieur.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q1__001`
Question Q1 (0,5 pt) : Indiquer le sens du transfert thermique par conduction à travers le fuselage. Justifier.
Corrigé (pour toi seulement) : Du chaud vers le froid : de l'intérieur (20 °C) vers l'extérieur (−53 °C).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De l'intérieur vers l'extérieur.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q2__000`
Question Q2 (0,75 pt) : Montrer que Φcond = (Tint − Text)·2π·λ·r·L/e.
Corrigé (pour toi seulement) : Tint − Text = Rth·Φcond ⇒ Φcond = (Tint − Text)/Rth avec Rth = e/(2πλrL), d'où l'expression.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation ΔT = Rth·Φ.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ = ΔT/Rth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution de Rth.
    → à la place, l'élève commet cette erreur : Inverse e et 2πλrL.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q2__001`
Question Q2 (0,75 pt) : Montrer que Φcond = (Tint − Text)·2π·λ·r·L/e.
Corrigé (pour toi seulement) : Tint − Text = Rth·Φcond ⇒ Φcond = (Tint − Text)/Rth avec Rth = e/(2πλrL), d'où l'expression.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation ΔT = Rth·Φ.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ = ΔT/Rth.
    → à la place, l'élève commet cette erreur : Φ = ΔT·Rth.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Substitution de Rth.
    → à la place, l'élève commet cette erreur : Inverse e et 2πλrL.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__000`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT = 73 K (signe correct).
    → à la place, l'élève commet cette erreur : Prend ΔT = 20 − 53 = −33.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Φ ≈ 7,7 kW.
    → à la place, l'élève commet cette erreur : Oublie le 2π.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q3__001`
Question Q3 (0,5 pt) : Vérifier que Φcond ≈ 7,7 kW.
Corrigé (pour toi seulement) : Φ = (20 − (−53))×2π×0,030×2,8×60/0,30 ≈ 7,7×10^3 W.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT = 73 K (signe correct).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Φ ≈ 7,7 kW.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__000`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cair = ρair·V·cair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec C (légèrement inférieure, explication).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q4__001`
Question Q4 (0,75 pt) : Exprimer Cair en fonction de cair, ρair et V ; calculer sa valeur et la comparer à C.
Corrigé (pour toi seulement) : Cair = ρair·V·cair = 1,3×1,4×10^3×1,0×10^3 ≈ 1,8×10^6 J/K, légèrement inférieure à C (C inclut aussi les sièges, les passagers…).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Cair = ρair·V·cair.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 1,8×10^6 J/K.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec C (légèrement inférieure, explication).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__000`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe ΔU = W + Q avec W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Température constante ⇒ ΔU = 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bilan des puissances avec les bons signes (Φcond cédé).
    → à la place, l'élève commet cette erreur : Compte Φcond comme reçu.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC = Φcond − Ppass.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q5__001`
Question Q5 (1 pt) : Montrer, avec le premier principe appliqué à l'air de l'habitacle en régime permanent, que PCVC = Φcond − Ppass.
Corrigé (pour toi seulement) : ΔU = W + Q avec W = 0 ; température constante ⇒ ΔU = 0, donc Q = 0. Q = (Ppass + PCVC − Φcond)·Δt = 0 ⇒ PCVC = Φcond − Ppass.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe ΔU = W + Q avec W = 0.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Température constante ⇒ ΔU = 0.
    → à la place, l'élève commet cette erreur : Écrit ΔU = Q ≠ 0.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bilan des puissances avec les bons signes (Φcond cédé).
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC = Φcond − Ppass.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__000`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : PCVC ≈ −6,3 kW.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation du signe négatif.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Climatisation.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kW (ou W).
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q6__001`
Question Q6 (1 pt) : Calculer PCVC et en déduire si le dispositif chauffe ou climatise.
Corrigé (pour toi seulement) : PCVC = 7,7 − 14 = −6,3 kW < 0 : le dispositif évacue de l'énergie, il fonctionne en climatisation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : PCVC ≈ −6,3 kW.
    → à la place, l'élève commet cette erreur : Calcule Ppass − Φcond = +6,3 kW puis conclut chauffage.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Interprétation du signe négatif.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Climatisation.
    → à la place, l'élève commet cette erreur : Conclut chauffage.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unité kW (ou W).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__000`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance nette reçue : 6,3 kW.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : E = Cair·(Tdéf − Tint).
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Tdéf ≈ 32 à 33 °C.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Unités cohérentes (J, K/°C).
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire (inconfort des passagers).

### Fiche `bilan-thermique-d-un-avion-en-altitude-de-croisiere__Q7__001`
Question Q7 (1,5 pt) : Le dispositif tombe en panne : calculer la température Tdéf atteinte par l'air au bout d'une heure (Φcond constant). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : L'air reçoit 14 − 7,7 = 6,3 kW. En 1 h : E = 6,3×10^3×3 600 ≈ 2,27×10^7 J. E = Cair·(Tdéf − Tint) ⇒ Tdéf = 20 + 2,27×10^7/1,8×10^6 ≈ 32,6 °C : difficilement supportable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Puissance nette reçue : 6,3 kW.
    → à la place, l'élève commet cette erreur : Utilise 14 kW sans retirer les pertes.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie en 1 h ≈ 2,3×10^7 J (3 600 s).
    → à la place, l'élève commet cette erreur : Prend Δt = 1 (heure non convertie).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : E = Cair·(Tdéf − Tint).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Tdéf ≈ 32 à 33 °C.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Unités cohérentes (J, K/°C).
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C6 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire (inconfort des passagers).
    → à la place, l'élève commet cette erreur : Pas de commentaire.

---
## Exercice : Cargo dirigeable
Contexte et données : Dirigeable : V = 180 000 m³ ; masse avant remplissage md = 65 t. Données : MHe = 4,0 g/mol ; R = 8,314 J·K^−1·mol^−1 ; T(K) = θ(°C) + 273 ; 1,0 bar = 1,0×10^5 Pa ; g = 9,8 m/s². Rempli d'hélium (gaz parfait) à P = 1,1 bar et θ = 25 °C. Propositions pour la poussée d'Archimède : Pa = ρair·V·g ; Pa = mair·V·g ; Pa = −ρair·V·g (vecteurs). Lecture sur la figure 1 : ρair(3 000 m) ≈ 0,87 kg/m³ ; ρair diminue avec l'altitude. Partie 2 : réservoir d'eau, diamètre en A dA = 3,0 m, sortie en B dB = 15 cm, ρeau = 1 000 kg/m³, H = zA − zB = 30 m ; Bernoulli : P + ½ρv² + ρgz = constante ; Dv = v·S ; pressions en A et B égales à la pression atmosphérique. Charge : morceau de bois de 8 t.

### Fiche `cargo-dirigeable__Q1__000`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m = P·V·M/(R·T).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions : bar → Pa, °C → K.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 3,2×10^7 g = 32 t.
    → à la place, l'élève commet cette erreur : Résultat en g interprété comme des kg.

### Fiche `cargo-dirigeable__Q1__001`
Question Q1 (0,75 pt) : Montrer que la masse d'hélium embarqué est proche de 32 tonnes.
Corrigé (pour toi seulement) : n = PV/(RT) et m = n·M ⇒ m = P·V·M/(R·T) = 1,1×10^5×180 000×4,0/(8,314×298) ≈ 3,2×10^7 g = 32 t.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m = P·V·M/(R·T).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions : bar → Pa, °C → K.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 3,2×10^7 g = 32 t.

### Fiche `cargo-dirigeable__Q2__000`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).
    → à la place, l'élève commet cette erreur : Choisit ρair·V·g.

### Fiche `cargo-dirigeable__Q2__001`
Question Q2 (0,25 pt) : Choisir, en justifiant, l'expression vectorielle de la poussée d'Archimède parmi Pa = ρair·V·g, Pa = mair·V·g, Pa = −ρair·V·g.
Corrigé (pour toi seulement) : Pa = −ρair·V·g : la poussée est verticale vers le haut, opposée à g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Choix de −ρair·V·g justifié par le sens (vers le haut, opposé à g).

### Fiche `cargo-dirigeable__Q3__001`
Question Q3 (0,5 pt) : Calculer la poussée d'Archimède à 3 000 m d'altitude.
Corrigé (pour toi seulement) : Lecture ρair(3 000 m) ≈ 0,87 kg/m³ ; Pa = 0,87×180 000×9,8 ≈ 1,5×10^6 N.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ρair ≈ 0,87 kg/m³ lu sur la figure.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pa ≈ 1,5×10^6 N.

### Fiche `cargo-dirigeable__Q4__000`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Diminue, car ρair diminue.

### Fiche `cargo-dirigeable__Q4__001`
Question Q4 (0,25 pt) : Préciser comment l'intensité de cette force évolue avec l'altitude.
Corrigé (pour toi seulement) : Pa est proportionnelle à ρair, qui diminue avec l'altitude : Pa diminue.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Diminue, car ρair diminue.
    → à la place, l'élève commet cette erreur : Dit qu'elle augmente car le dirigeable « monte ».

### Fiche `cargo-dirigeable__Q5__000`
Question Q5 (0,5 pt) : À l'aide d'une loi de Newton (à citer), déterminer la relation entre le poids P et la poussée Pa en vol rectiligne à vitesse et altitude constantes.
Corrigé (pour toi seulement) : Système {dirigeable}, référentiel terrestre galiléen. Principe d'inertie : mouvement rectiligne uniforme ⇒ P + Pa = 0, donc Pa = −P (Pa = P en norme).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 1re loi de Newton citée (ou 2e avec a = 0).
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : P + Pa = 0 (vecteurs).

### Fiche `cargo-dirigeable__Q6__000`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : mcharge = Pa/g − mHe − md.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 60 t.

### Fiche `cargo-dirigeable__Q6__001`
Question Q6 (0,75 pt) : Vérifier que la charge maximale transportable à 3 000 m est proche de 60 tonnes.
Corrigé (pour toi seulement) : (mHe + md + mcharge)·g ≤ Pa ⇒ mcharge ≤ Pa/g − mHe − md = 1,53×10^6/9,8 − 32×10^3 − 65×10^3 ≈ 60×10^3 kg.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition P ≤ Pa avec la masse totale (hélium + dirigeable + charge).
    → à la place, l'élève commet cette erreur : Oublie la masse de l'hélium (≈ 92 t).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : mcharge = Pa/g − mHe − md.
    → à la place, l'élève commet cette erreur : Oublie de diviser Pa par g.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 60 t.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `cargo-dirigeable__Q7__001`
Question Q7 (0,5 pt) : Montrer, par la conservation du débit volumique, que vA est négligeable devant vB.
Corrigé (pour toi seulement) : vA·SA = vB·SB ⇒ vA/vB = (dB/dA)² = (0,15/3,0)² = 2,5×10^−3 : vA est négligeable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA/vB = SB/SA = (dB/dA)².
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport ≈ 2,5×10^−3, d'où la conclusion.
    → à la place, l'élève commet cette erreur : Conclut sans calculer le rapport.

### Fiche `cargo-dirigeable__Q8__000`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q8__001`
Question Q8 (0,5 pt) : Avec Bernoulli entre A et B (pressions atmosphériques), montrer que vB = √(2gH).
Corrigé (pour toi seulement) : PA = PB et vA négligeable : ρ·g·zA = ½ρvB² + ρ·g·zB ⇒ vB² = 2g(zA − zB) = 2gH.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, simplifications PA = PB et vA ≈ 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = √(2gH) avec zA − zB = H.

### Fiche `cargo-dirigeable__Q9__000`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire critique (modèle idéal, durée sous-estimée).

### Fiche `cargo-dirigeable__Q9__001`
Question Q9 (1 pt) : Déterminer la durée minimale de vidange de l'eau nécessaire au chargement du morceau de bois de 8 t. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Masse d'eau à vider : 8 t, soit V = 8 m³. vB = √(2×9,8×30) ≈ 24 m/s ; Dv = vB·π(dB/2)² ≈ 0,43 m³/s ; Δt = V/Dv ≈ 19 s. Durée très courte, optimiste : fluide supposé parfait, frottements négligés.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Volume d'eau à vider = 8 m³.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Débit Dv ≈ 0,43 m³/s (section π·dB²/4).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt ≈ 19 s.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire critique (modèle idéal, durée sous-estimée).
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

---
## Exercice : Coloration de la laine
Contexte et données : Synthèse d'un colorant à partir d'acide sulfanilique (M = 173,2 g/mol) et de β-naphtol (M = 144,2 g/mol), avec l'acide nitreux HNO2 en excès ; colorant M = 328,3 g/mol ; stœchiométrie 1 : 1 : 1 entre acide sulfanilique, β-naphtol et colorant. Étape 1 du mécanisme : l'ion nitrite NO2− (oxygène porteur d'une charge négative et de doublets non liants) réagit avec H+. Masses introduites : 0,87 g d'acide sulfanilique et 0,72 g de β-naphtol ; masse obtenue 1,53 g. Spectre d'absorption du colorant : maximum vers 480 nm (bleu) ; sur le cercle chromatique, la couleur complémentaire du bleu est l'orange. Vinaigre à 8° : C0 attendue = 1,360 mol/L ; VA = 10,0 mL de vinaigre dilué 10 fois titrés par la soude CB = 0,10 mol/L (bleu de thymol) ; CH3COOH + HO− → CH3COO− + H2O. Douze titrages : VE1 = 13,50 mL ; les concentrations C vont de 1,350 à 1,375 mol/L. Propositions : moyenne 1,9155 / 1,3750 / 1,3621 ; écart-type 0,009 / 0,237 / 1,370. u(Cmoy) = σ/√n ; compatibilité : |x − xref|/u(x).

### Fiche `coloration-de-la-laine__Q10__000`
Question Q10 (0,5 pt) : Montrer que u(Cmoy) = 0,003 mol/L et écrire le résultat avec le bon nombre de chiffres significatifs.
Corrigé (pour toi seulement) : u = 0,009/√12 ≈ 0,0026 → 0,003 mol/L (arrondi par excès) ; C = 1,362 ± 0,003 mol/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u = σ/√12 ≈ 0,003.
    → à la place, l'élève commet cette erreur : Divise par 12.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : C = 1,362 mol/L (décimales cohérentes avec u).
    → à la place, l'élève commet cette erreur : Écrit 1,3621 ± 0,003.

### Fiche `coloration-de-la-laine__Q11__000`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 0,7.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `coloration-de-la-laine__Q11__001`
Question Q11 (0,5 pt) : Conclure sur l'accord avec la concentration de l'étiquette (1,360 mol/L).
Corrigé (pour toi seulement) : z = |1,362 − 1,360|/0,003 ≈ 0,7 < 2 : accord.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : z ≈ 0,7.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z < 2 : accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car les valeurs diffèrent.

### Fiche `coloration-de-la-laine__Q1__000`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Formé puis consommé au cours du mécanisme.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `coloration-de-la-laine__Q1__001`
Question Q1 (0,25 pt) : Définir un intermédiaire réactionnel.
Corrigé (pour toi seulement) : Espèce formée lors d'une étape du mécanisme et consommée lors d'une étape ultérieure (absente du bilan).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Formé puis consommé au cours du mécanisme.

### Fiche `coloration-de-la-laine__Q3__000`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site donneur : doublet non liant de O− (riche en électrons).
    → à la place, l'élève commet cette erreur : Désigne l'azote comme site donneur sans justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune).
    → à la place, l'élève commet cette erreur : Inverse donneur et accepteur.

### Fiche `coloration-de-la-laine__Q3__001`
Question Q3 (0,5 pt) : Identifier, en justifiant, les sites donneur et accepteur de doublets dans l'étape 1.
Corrigé (pour toi seulement) : Donneur : un doublet non liant de l'oxygène chargé négativement de NO2− (site riche en électrons). Accepteur : l'ion H+ (lacune électronique).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Site donneur : doublet non liant de O− (riche en électrons).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Site accepteur : H+ (lacune).
    → à la place, l'élève commet cette erreur : Inverse donneur et accepteur.
