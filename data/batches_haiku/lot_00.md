# Lot 00 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_00.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Acidité des sols
Contexte et données : Acide fulvique (groupes entourés : alcool, acide carboxylique, cétone). Couples H2CO3/HCO3− (pKA1) et HCO3−/CO3^2− (pKA2). Figure 2 (diagramme de distribution) : espèce 1 majoritaire à pH faible, espèce 2 au milieu, espèce 3 à pH élevé ; les courbes 1 et 2 se croisent à pH ≈ 6,4. Terre de bruyère : pH ≈ 5. Chaulage avec Ca(OH)2 : solution S, m = 0,250 g dans V = 200 mL ; Ke = 1,00×10^−14 ; M(Ca(OH)2) = 74,0 g/mol ; 1 ha = 1,00×10^4 m² ; 1 t = 1,00×10^3 kg. Figure 3 : pour 100 g de terre, il faut n = 2,5 mmol d'ions calcium pour atteindre pH = 6,50. Masse de sol à chauler (en tonnes) : mc = 1,4×S×e (S en m², e en m). Parcelle de 1,00 ha traitée sur 10,0 cm, pH visé 6,50.

### Fiche `acidite-des-sols__Q10__000`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(HO−) = 2·n(Ca(OH)2).
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (1,69×10^−2).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = m/M.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 0,200 L.
    → à la place, l'élève commet cette erreur : V = 200 L.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : 3,38×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `acidite-des-sols__Q10__001`
Question Q10 (1 pt) : Montrer que [HO−] = 3,38×10^−2 mol/L dans la solution S.
Corrigé (pour toi seulement) : n(HO−) = 2·n(Ca(OH)2) = 2m/M ⇒ [HO−] = 2×0,250/(74,0×0,200) ≈ 3,38×10^−2 mol/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(HO−) = 2·n(Ca(OH)2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n = m/M.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : V = 0,200 L.
    → à la place, l'élève commet cette erreur : Unité absente du résultat final.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 3,38×10^−2 mol/L.

### Fiche `acidite-des-sols__Q11__000`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : [H3O+] = Ke/[HO−].
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q11__001`
Question Q11 (0,5 pt) : En déduire le pH de la solution S.
Corrigé (pour toi seulement) : [H3O+] = Ke/[HO−] ⇒ pH = −log(1,00×10^−14/3,38×10^−2) ≈ 12,5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : [H3O+] = Ke/[HO−].
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pH ≈ 12,5.

### Fiche `acidite-des-sols__Q12__000`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de sol 1,4×10^3 t (e = 0,100 m).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion des tonnes en g.
    → à la place, l'élève commet cette erreur : Nombre de chiffres significatifs aberrant (6 ou 7 chiffres recopiés de la calculatrice).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité pour la parcelle entière.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(Ca2+) ≈ 3,5×10^4 mol.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 2,6 t.
- C8 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur la vraisemblance.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `acidite-des-sols__Q12__001`
Question Q12 (2 pt) : Déterminer la masse de Ca(OH)2 nécessaire pour amener le pH de la parcelle à 6,50. (Résolution de problème.)
Corrigé (pour toi seulement) : mc = 1,4×1,00×10^4×0,100 = 1,4×10^3 t de sol. Figure 3 : 2,5 mmol de Ca2+ pour 100 g. Proportionnalité : n = 2,5×1,4×10^9/100 ≈ 3,5×10^7 mmol = 3,5×10^4 mol de Ca2+ = n(Ca(OH)2). m = 3,5×10^4×74,0 ≈ 2,6×10^6 g ≈ 2,6 t : réaliste pour un hectare.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Masse de sol 1,4×10^3 t (e = 0,100 m).
    → à la place, l'élève commet cette erreur : e = 10,0 m (cm non converti).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : 2,5 mmol pour 100 g lus à pH 6,50.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversion des tonnes en g.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité pour la parcelle entière.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca2+) ≈ 3,5×10^4 mol.
- C6 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Ca(OH)2) = n(Ca2+).
- C7 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : m ≈ 2,6 t.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C8 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur la vraisemblance.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `acidite-des-sols__Q2__000`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : cède un proton H+.

### Fiche `acidite-des-sols__Q2__001`
Question Q2 (0,5 pt) : Préciser la famille qui contribue à l'acidité de la molécule.
Corrigé (pour toi seulement) : La famille des acides carboxyliques : le groupe COOH peut céder un proton H+.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide carboxylique.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Justification : cède un proton H+.

### Fiche `acidite-des-sols__Q3__000`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 2 = HCO3−.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.

### Fiche `acidite-des-sols__Q3__001`
Question Q3 (0,75 pt) : Donner la formule des espèces 1, 2 et 3 du diagramme de distribution.
Corrigé (pour toi seulement) : 1 : H2CO3 ; 2 : HCO3− ; 3 : CO3^2−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 1 = H2CO3.
    → à la place, l'élève commet cette erreur : Inverse les espèces 1 et 3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 2 = HCO3−.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Espèce 3 = CO3^2−.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).

### Fiche `acidite-des-sols__Q4__000`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide d'un couple et base de l'autre.

### Fiche `acidite-des-sols__Q4__001`
Question Q4 (0,5 pt) : Préciser, en justifiant, le terme qualifiant le comportement acido-basique de l'espèce 2.
Corrigé (pour toi seulement) : HCO3− est la base du couple H2CO3/HCO3− et l'acide du couple HCO3−/CO3^2− : espèce amphotère.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Amphotère (ampholyte).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Acide d'un couple et base de l'autre.
    → à la place, l'élève commet cette erreur : Pas de justification.

### Fiche `acidite-des-sols__Q5__000`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q5__001`
Question Q5 (0,5 pt) : Donner l'expression de KA1.
Corrigé (pour toi seulement) : KA1 = ([HCO3−]/c°)·([H3O+]/c°)/([H2CO3]/c°).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : KA1 = [HCO3−][H3O+]/([H2CO3]·c°).

### Fiche `acidite-des-sols__Q6__000`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Identification de pH = −log[H3O+] et réarrangement.

### Fiche `acidite-des-sols__Q6__001`
Question Q6 (0,75 pt) : En déduire pH = pKA1 + log([HCO3−]/[H2CO3]).
Corrigé (pour toi seulement) : pKA1 = −log KA1 = −log([H3O+]/c°) − log([HCO3−]/[H2CO3]) = pH − log([HCO3−]/[H2CO3]), d'où la relation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 = −log KA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Propriété log(a·b) = log a + log b.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Identification de pH = −log[H3O+] et réarrangement.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `acidite-des-sols__Q7__000`
Question Q7 (0,75 pt) : Estimer pKA1 avec la figure 2, en justifiant à partir de la relation précédente.
Corrigé (pour toi seulement) : Si [HCO3−] = [H2CO3], log 1 = 0 donc pH = pKA1 : abscisse de l'intersection des courbes 1 et 2, pKA1 ≈ 6,4.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Concentrations égales ⇒ pH = pKA1.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intersection des courbes 1 et 2.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : pKA1 ≈ 6,4.

### Fiche `acidite-des-sols__Q8__000`
Question Q8 (0,5 pt) : Indiquer, en justifiant, l'espèce prédominante dans la terre de bruyère (pH ≈ 5).
Corrigé (pour toi seulement) : pH ≈ 5 < pKA1 ≈ 6,4 : H2CO3 prédomine.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison pH < pKA1.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H2CO3.

### Fiche `acidite-des-sols__Q9__000`
Question Q9 (0,5 pt) : Écrire l'équation de dissolution de Ca(OH)2(s) dans l'eau.
Corrigé (pour toi seulement) : Ca(OH)2(s) → Ca2+(aq) + 2HO−(aq).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Ca(OH)2 → Ca2+ + 2HO−.

### Fiche `acidite-des-sols__Q9__001`
Question Q9 (0,5 pt) : Écrire l'équation de dissolution de Ca(OH)2(s) dans l'eau.
Corrigé (pour toi seulement) : Ca(OH)2(s) → Ca2+(aq) + 2HO−(aq).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ca(OH)2 → Ca2+ + 2HO−.
    → à la place, l'élève commet cette erreur : Écrit Ca+.

---
## Exercice : Acidité totale d'un vin
Contexte et données : L'acide tartrique possède deux groupes hydroxyle (OH) et deux groupes carboxyle (COOH). Données : pKA(H2CO3/HCO3−) = 6,4 ; pKA(HCO3−/CO3^2−) = 10,3 ; M(H2SO4) = 98,1 g/mol ; M(acide tartrique) = 150,0 g/mol. Indicateurs : jaune d'alizarine R 1,9–3,3 ; bleu de bromothymol 6,0–7,6 ; phénolphtaléine 8,2–10,0. u(moyenne) = s/√n ; comparaison : |Xmes − Xref|/u. Le vin est dégazé sous vide pour éliminer l'acide carbonique, puis titré par la soude ; l'équivalence est atteinte à pH = 7,0 ; pH du vin entre 2,70 et 3,70. Acidité totale AT = concentration en masse équivalente en H2SO4 ; réglementation : 3,0 à 6,0 g/L. H2SO4 + 2HO− → SO4^2− + 2H2O ; CB = 0,100 mol/L ; VA = 5,0 mL ; VB = 3,5 mL. Valeur souhaitée par le viticulteur : 3,45 g/L. Dix mesures (g/L) : 3,41 ; 3,38 ; 3,52 ; 3,45 ; 3,43 ; 3,45 ; 3,44 ; 3,41 ; 3,42 ; 3,40 (écart-type s ≈ 3,84×10^−2). En Alsace, AT est exprimée en équivalent acide tartrique (diacide H2A) : propositions a. 3,0–6,0 g/L ; b. 4,6–9,2 g/L ; c. 1,8–3,2 g/L.

### Fiche `acidite-totale-d-un-vin__Q2__000`
Question Q2 (0,5 pt) : Nommer les familles fonctionnelles correspondant aux groupes de l'acide tartrique.
Corrigé (pour toi seulement) : Groupe hydroxyle → alcool ; groupe carboxyle → acide carboxylique.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Alcool.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.

### Fiche `acidite-totale-d-un-vin__Q2__001`
Question Q2 (0,5 pt) : Nommer les familles fonctionnelles correspondant aux groupes de l'acide tartrique.
Corrigé (pour toi seulement) : Groupe hydroxyle → alcool ; groupe carboxyle → acide carboxylique.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Alcool.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Acide carboxylique.

### Fiche `acidite-totale-d-un-vin__Q3__000`
Question Q3 (0,5 pt) : Décrire le diagramme de prédominance des couples H2CO3/HCO3− et HCO3−/CO3^2−.
Corrigé (pour toi seulement) : pH < 6,4 : H2CO3 prédomine ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 6,4 et 10,3.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ordre H2CO3 / HCO3− / CO3^2− quand le pH augmente.

### Fiche `acidite-totale-d-un-vin__Q3__001`
Question Q3 (0,5 pt) : Décrire le diagramme de prédominance des couples H2CO3/HCO3− et HCO3−/CO3^2−.
Corrigé (pour toi seulement) : pH < 6,4 : H2CO3 prédomine ; 6,4 < pH < 10,3 : HCO3− ; pH > 10,3 : CO3^2−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Frontières à 6,4 et 10,3.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ordre H2CO3 / HCO3− / CO3^2− quand le pH augmente.
    → à la place, l'élève commet cette erreur : Ordre inversé.

### Fiche `acidite-totale-d-un-vin__Q4__000`
Question Q4 (0,5 pt) : En déduire pourquoi il faut éliminer l'acide carbonique avant le titrage.
Corrigé (pour toi seulement) : Au pH du vin (2,7–3,7 < 6,4), l'acide carbonique H2CO3 prédomine ; étant un acide, il réagirait avec HO− et fausserait le titrage.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au pH du vin, H2CO3 est la forme présente.
    → à la place, l'élève commet cette erreur : Dit que CO3^2− prédomine dans le vin.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Il serait titré par la soude : résultat faussé.

### Fiche `acidite-totale-d-un-vin__Q4__001`
Question Q4 (0,5 pt) : En déduire pourquoi il faut éliminer l'acide carbonique avant le titrage.
Corrigé (pour toi seulement) : Au pH du vin (2,7–3,7 < 6,4), l'acide carbonique H2CO3 prédomine ; étant un acide, il réagirait avec HO− et fausserait le titrage.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Au pH du vin, H2CO3 est la forme présente.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Il serait titré par la soude : résultat faussé.
    → à la place, l'élève commet cette erreur : Justifie seulement par « les bulles gênent ».

### Fiche `acidite-totale-d-un-vin__Q5__000`
Question Q5 (0,5 pt) : Indiquer, en justifiant, l'indicateur coloré à utiliser.
Corrigé (pour toi seulement) : Le pH à l'équivalence (7,0) doit être dans la zone de virage : bleu de bromothymol (6,0–7,6).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Critère : pHéq dans la zone de virage.
    → à la place, l'élève commet cette erreur : Choisit d'après le pH du vin (jaune d'alizarine).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bleu de bromothymol.
    → à la place, l'élève commet cette erreur : Choisit la phénolphtaléine.

### Fiche `acidite-totale-d-un-vin__Q5__001`
Question Q5 (0,5 pt) : Indiquer, en justifiant, l'indicateur coloré à utiliser.
Corrigé (pour toi seulement) : Le pH à l'équivalence (7,0) doit être dans la zone de virage : bleu de bromothymol (6,0–7,6).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Critère : pHéq dans la zone de virage.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bleu de bromothymol.

### Fiche `acidite-totale-d-un-vin__Q6__000`
Question Q6 (0,75 pt) : Déterminer l'acidité totale AT du vin (VA = 5,0 mL, VB = 3,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : CA·VA = CB·VB/2 ⇒ CA = 0,100×3,5/(2×5,0) = 3,5×10^−2 mol/L ; AT = CA·M(H2SO4) = 3,5×10^−2×98,1 ≈ 3,4 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (AT ≈ 6,9 g/L).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : CA = 3,5×10^−2 mol/L.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : AT ≈ 3,4 g/L.

### Fiche `acidite-totale-d-un-vin__Q6__001`
Question Q6 (0,75 pt) : Déterminer l'acidité totale AT du vin (VA = 5,0 mL, VB = 3,5 mL).
Corrigé (pour toi seulement) : À l'équivalence : CA·VA = CB·VB/2 ⇒ CA = 0,100×3,5/(2×5,0) = 3,5×10^−2 mol/L ; AT = CA·M(H2SO4) = 3,5×10^−2×98,1 ≈ 3,4 g/L.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation à l'équivalence avec le facteur 2.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (AT ≈ 6,9 g/L).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : CA = 3,5×10^−2 mol/L.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : AT ≈ 3,4 g/L.
    → à la place, l'élève commet cette erreur : Utilise la masse molaire de l'acide tartrique.

### Fiche `acidite-totale-d-un-vin__Q7__000`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q7__001`
Question Q7 (0,5 pt) : Calculer la moyenne de AT et l'incertitude-type u ; écrire le résultat avec un nombre adapté de chiffres significatifs.
Corrigé (pour toi seulement) : Moyenne ≈ 3,431 g/L ; u = s/√10 = 3,84×10^−2/√10 ≈ 1,2×10^−2 → 0,02 g/L (arrondi par excès) ; AT = 3,43 ± 0,02 g/L.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Moyenne ≈ 3,43 et u ≈ 0,01 à 0,02 g/L.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écriture AT = 3,43 ± 0,02 g/L (cohérence des décimales).

### Fiche `acidite-totale-d-un-vin__Q8__000`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 (< 2), donc en accord.
    → à la place, l'élève commet cette erreur : Conclut au désaccord car 3,43 ≠ 3,45.

### Fiche `acidite-totale-d-un-vin__Q8__001`
Question Q8 (0,25 pt) : Comparer l'acidité totale moyenne à la valeur souhaitée (3,45 g/L). Conclure.
Corrigé (pour toi seulement) : z = |3,43 − 3,45|/0,02 = 1 < 2 : en accord avec la valeur souhaitée.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : z ≈ 1 (< 2), donc en accord.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `acidite-totale-d-un-vin__Q9__000`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des masses molaires (150,0/98,1), d'où la proposition b.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `acidite-totale-d-un-vin__Q9__001`
Question Q9 (0,25 pt) : Choisir la proposition exacte (a, b ou c) pour l'acidité totale en Alsace et justifier.
Corrigé (pour toi seulement) : Même stœchiométrie (diacides) : AT_Alsace = AT × 150,0/98,1. Pour 3,0 g/L → 4,6 g/L ; pour 6,0 g/L → 9,2 g/L : proposition b.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Rapport des masses molaires (150,0/98,1), d'où la proposition b.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.

---
## Exercice : Analyse d'un comprimé d'aspirine
Contexte et données : Comprimé d'aspirine 500 mg saisi par les douanes. L'aspirine contient un groupe carboxyle (COOH) et un groupe ester (COO–C) sur un cycle benzénique. Table IR : O–H acide carboxylique 2 500–3 200 cm^−1 (large) ; O–H alcool 3 200–3 400 ; C=O ester 1 700–1 740 ; C=O acide 1 680–1 710 (fines). Le spectre de l'échantillon présente une bande large entre 2 500 et 3 200 cm^−1 et des bandes fortes et fines vers 1 700 cm^−1. Solution S : comprimé dissous dans V = 500,0 mL ; Va = 20,0 mL titrés par la soude Cb = 1,00×10^−2 mol/L, préparée à partir de C0 = 5,00×10^−2 mol/L. Verrerie : fioles jaugées 50,0 / 100,0 / 200,0 mL ; pipettes jaugées 1,0 / 2,0 / 10,0 / 25,0 mL. Courbe pH-métrique : la méthode des tangentes donne VE ≈ 8,8 mL. Tolérance de la pharmacopée : ±15 % de la masse affichée ; M(aspirine) = 180,2 g/mol.

### Fiche `analyse-d-un-comprime__Q1__000`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Ester → ester.

### Fiche `analyse-d-un-comprime__Q1__001`
Question Q1 (0,5 pt) : Identifier les groupes caractéristiques de l'aspirine et nommer la famille fonctionnelle associée à chacun.
Corrigé (pour toi seulement) : Groupe carboxyle COOH → famille des acides carboxyliques ; groupe ester COOC → famille des esters.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Carboxyle → acide carboxylique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Ester → ester.
    → à la place, l'élève commet cette erreur : Nomme le groupe ester « cétone » ou « éther ».

### Fiche `analyse-d-un-comprime__Q2__000`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bande O–H acide (2 500–3 200 cm^−1, large).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».

### Fiche `analyse-d-un-comprime__Q2__001`
Question Q2 (0,5 pt) : Justifier que le spectre IR peut correspondre à celui de l'aspirine.
Corrigé (pour toi seulement) : Bande large entre 2 500 et 3 200 cm^−1 : O–H d'acide carboxylique ; bandes fortes et fines vers 1 700 cm^−1 : C=O (ester et acide). Compatible avec l'aspirine.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bande O–H acide (2 500–3 200 cm^−1, large).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bandes C=O vers 1 700 cm^−1, reliées aux groupes de l'aspirine.

### Fiche `analyse-d-un-comprime__Q3__000`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q3__001`
Question Q3 (0,5 pt) : Sélectionner la verrerie utilisée pour diluer la soude (de C0 = 5,00×10^−2 à Cb = 1,00×10^−2 mol/L). Justifier.
Corrigé (pour toi seulement) : Facteur de dilution F = C0/Cb = 5 = Vfiole/Vpipette : pipette jaugée de 10,0 mL et fiole jaugée de 50,0 mL.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Facteur de dilution 5 (ou C0·V0 = Cb·Vb).
    → à la place, l'élève commet cette erreur : Facteur inversé (0,2).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pipette de 10,0 mL et fiole de 50,0 mL.

### Fiche `analyse-d-un-comprime__Q4__000`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Produits A− et H2O, équation équilibrée.

### Fiche `analyse-d-un-comprime__Q4__001`
Question Q4 (0,5 pt) : Écrire l'équation de la réaction support du titrage entre l'ion hydroxyde et l'aspirine (notée AH).
Corrigé (pour toi seulement) : AH(aq) + HO−(aq) → A−(aq) + H2O(ℓ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs AH et HO−.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Produits A− et H2O, équation équilibrée.
    → à la place, l'élève commet cette erreur : Produit H3O+.

### Fiche `analyse-d-un-comprime__Q5__000`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q5__001`
Question Q5 (0,25 pt) : Définir l'équivalence d'un titrage.
Corrigé (pour toi seulement) : Les réactifs ont été introduits dans les proportions stœchiométriques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Réactifs dans les proportions stœchiométriques (changement de réactif limitant).

### Fiche `analyse-d-un-comprime__Q6__000`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q6__001`
Question Q6 (0,5 pt) : Déterminer le volume à l'équivalence en précisant la méthode.
Corrigé (pour toi seulement) : Méthode des tangentes (ou maximum de dpH/dV) : VE ≈ 8,8 mL.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Méthode nommée (tangentes ou dérivée).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : VE ≈ 8,8 mL.

### Fiche `analyse-d-un-comprime__Q7__000`
Question Q7 (1,25 pt) : Vérifier si les comprimés saisis sont commercialisables (±15 % de 500 mg). (Résolution de problème.)
Corrigé (pour toi seulement) : n(AH) dans 20,0 mL = Cb·VE = 1,00×10^−2×8,8×10^−3 = 8,8×10^−5 mol. Facteur 500,0/20,0 = 25 ⇒ n = 2,2×10^−3 mol ⇒ m = 2,2×10^−3×180,2 ≈ 0,40 g. Intervalle accepté : 425 à 575 mg. 400 mg < 425 mg : non commercialisable.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation à l'équivalence n(AH) = Cb·VE.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Facteur 25 (on n'a titré que 20 mL sur 500 mL).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,40 g.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Intervalle 425–575 mg.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Non commercialisable.

---
## Exercice : Au bonheur des hippocampes
Contexte et données : Aquarium fermé par un couvercle, parois et couvercle en plexiglas : H = 0,40 m ; L = 0,60 m ; P = 0,40 m ; épaisseur e = 8,0×10^−3 m ; λPMMA = 0,17 W·m^−1·°C^−1. Eau souhaitée à 26 °C (hippocampes : entre 24 et 28 °C) ; air ambiant constant à 20 °C. Φ = Δθ/Rth ; Rth = e/(ST·λ) ; conduction par les 4 parois latérales et le couvercle seulement (pas le fond). Puissance solaire absorbée PS ≈ 30 W, chauffage électrique coupé. Équation : m·c·dθ/dt + θ/Rth = θair/Rth + PS ; solution θ(t) = θ0·e^(−t/τ) + (θair + Rth·PS)·(1 − e^(−t/τ)), τ = m·c·Rth. Données : m = 100 kg ; c = 3 930 J·kg^−1·°C^−1 ; θ0 = 26 °C ; Rth = 0,046 °C/W.

### Fiche `au-bonheur-des-hippocampes__Q1__000`
Question Q1 (0,5 pt) : Nommer les trois modes de transfert thermique pouvant refroidir l'eau de l'aquarium.
Corrigé (pour toi seulement) : Conduction, convection, rayonnement.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,5 pt) [VALIDÉ] la copie doit contenir clairement : Conduction, convection et rayonnement.
