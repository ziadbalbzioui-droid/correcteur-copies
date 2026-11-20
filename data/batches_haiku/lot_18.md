# Lot 18 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `/Users/ziadbalbzioui/correcteur copie/data/copies_haiku/lot_18.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Traitement de surface d'une pièce de jeu d'échecs
Contexte et données : Anodisation de l'aluminium en alumine Al2O3 dans un bain d'acide sulfurique. Acide sulfurique commercial : M = 98,1 g/mol, densité 1,83, titre massique 98 %, pictogramme « corrosif ». M(Al2O3) = 102 g/mol ; ρeau = 1,0 kg/L ; couples Al2O3/Al, H+/H2, O2/H2O ; F = 96 500 C/mol ; anode = électrode siège d'une oxydation, cathode = siège d'une réduction. La pièce est l'anode, la cathode est en graphite. Électrolyse : 40 min à I = 0,55 A. Coloration possible si l'épaisseur d'alumine est d'au moins 15 µm ; ρalumine = 3,97 g/cm³ ; masse théorique d'alumine 0,23 g ; surface de la pièce 25 cm² ; épaisseur réelle ≈ 19 µm.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__000`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Q = I·Δt.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Al2O3) = n(e−)/6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q8__001`
Question Q8 (1,25 pt) : Déterminer la masse théorique d'alumine produite (40 min, 0,55 A). (Résolution de problème.)
Corrigé (pour toi seulement) : Q = I·Δt = n(e−)·F ; n(Al2O3) = n(e−)/6 ⇒ m = I·Δt·M/(6F) = 0,55×2 400×102/(6×96 500) ≈ 0,23 g.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Q = I·Δt.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n(e−) = Q/F.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(Al2O3) = n(e−)/6.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δt = 2 400 s.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : m ≈ 0,23 g.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__000`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison avec 15 µm : possible.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `traitement-de-surface-d-une-piece-de-jeu-d-echecs__Q9__001`
Question Q9 (0,5 pt) : Avec un rendement de 100 %, déterminer si la coloration est possible.
Corrigé (pour toi seulement) : e = m/(ρ·S) = 0,23/(3,97×25) ≈ 2,3×10^−3 cm = 23 µm ≥ 15 µm : coloration possible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : e ≈ 23 µm (conversions).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison avec 15 µm : possible.

---
## Exercice : Traitement des eaux d'un bassin d'orage
Contexte et données : Bouée instrumentée : son immersion ne doit pas dépasser 20 % de son volume. Vbouée = 6,7×10^−3 m³ ; m = 1,0 kg ; ρeau = 1,00×10^3 kg/m³ ; g = 9,81 N/kg ; A = ρf·Vf·g. Taux de dioxygène normal : 6 à 8 mg/L ; le taux est descendu à 4 mg/L. Aérateur à jet : conduite horizontale qui se rétrécit, dA = 55 mm, dB = 33 mm, vA = 5,6 m/s. Veau du bassin = 172 m³. Bernoulli : p + ½ρv² + ρgz = constante ; eau incompressible, régime permanent. Propositions pour le débit : DV = v/S ; DV = S·v ; DV = v²·S. L'eau doit être évacuée en moins de 2 h ; l'aérateur fait assimiler 6 mg de dioxygène par litre d'eau brassé.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__000`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion m³ → L et m = 344 g.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q10__001`
Question Q10 (0,5 pt) : Montrer qu'il faut ajouter 344 g de dioxygène pour atteindre 6 mg/L.
Corrigé (pour toi seulement) : Augmentation de 2 mg/L sur 172 m³ = 172×10^3 L : m = 2×172×10^3 = 3,44×10^5 mg = 344 g.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmentation nécessaire : 6 − 4 = 2 mg/L.
    → à la place, l'élève commet cette erreur : Utilise 6 mg/L au lieu de 2 mg/L (1 032 g).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversion m³ → L et m = 344 g.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__000`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Proportionnalité : V = m/6 mg/L.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 57 m³.
    → à la place, l'élève commet cette erreur : Oublie la conversion g → mg.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q11__001`
Question Q11 (0,5 pt) : Calculer le volume d'eau à brasser pour assimiler cette masse de dioxygène (6 mg par litre brassé).
Corrigé (pour toi seulement) : V = 344×10^3 mg/6 mg/L ≈ 5,7×10^4 L = 57 m³.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Proportionnalité : V = m/6 mg/L.
    → à la place, l'élève commet cette erreur : Multiplie par 6 au lieu de diviser.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 57 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q12__001`
Question Q12 (0,75 pt) : Déterminer si l'oxygénation peut être faite en moins de deux heures.
Corrigé (pour toi seulement) : Δt = V/DV = 57/1,3×10^−2 ≈ 4,4×10^3 s ≈ 1,2 h < 2 h : c'est possible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δt = V/DV.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 4,4×10^3 s ≈ 1,2 h.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 h : possible.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__000`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Poids et poussée d'Archimède nommés.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Directions et sens corrects, forces qui se compensent.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q1__001`
Question Q1 (0,5 pt) : Nommer les deux forces exercées sur la bouée à l'équilibre et donner leurs caractéristiques.
Corrigé (pour toi seulement) : Poids P (vertical, vers le bas, appliqué en G) et poussée d'Archimède A (verticale, vers le haut) ; à l'équilibre elles se compensent.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Poids et poussée d'Archimède nommés.
    → à la place, l'élève commet cette erreur : Cite une « force de flottaison » et une « force de l'eau » sans les nommer correctement.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Directions et sens corrects, forces qui se compensent.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__000`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Égalité P = A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.
    → à la place, l'élève commet cette erreur : Vimm = ρeau/m.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q2__001`
Question Q2 (0,5 pt) : Déterminer le volume immergé Vimm de la bouée à l'équilibre.
Corrigé (pour toi seulement) : P = A ⇒ m·g = ρeau·Vimm·g ⇒ Vimm = m/ρeau = 1,0/1,00×10^3 = 1,0×10^−3 m³.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Égalité P = A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Vimm = 1,0×10^−3 m³.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__000`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 20 % : condition respectée.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q3__001`
Question Q3 (0,5 pt) : En déduire la proportion du volume immergé par rapport au volume total. Commenter.
Corrigé (pour toi seulement) : 1,0×10^−3/6,7×10^−3 ≈ 0,15 = 15 % < 20 % : les instruments restent hors de l'eau.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 15 %.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 20 % : condition respectée.
    → à la place, l'élève commet cette erreur : Pas de comparaison à 20 %.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__000`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités (DV en m³/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : DV = S·v.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q4__001`
Question Q4 (0,5 pt) : Choisir la formule du débit volumique (v/S, S·v ou v²·S) en justifiant par une analyse des unités.
Corrigé (pour toi seulement) : DV en m³/s. S·v : m²×m/s = m³/s, convient ; v/S donne m^−1·s^−1 et v²·S donne m^4·s^−2 : ne conviennent pas.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Analyse des unités (DV en m³/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : DV = S·v.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q5__000`
Question Q5 (0,5 pt) : Montrer que le débit volumique vaut DV = 1,3×10^−2 m³/s.
Corrigé (pour toi seulement) : DV = SA·vA = π(dA/2)²·vA = π×(27,5×10^−3)²×5,6 ≈ 1,3×10^−2 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : SA = π(dA/2)².
    → à la place, l'élève commet cette erreur : Utilise π·dA² (diamètre au lieu du rayon).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : DV ≈ 1,3×10^−2 m³/s (mm convertis).

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q5__001`
Question Q5 (0,5 pt) : Montrer que le débit volumique vaut DV = 1,3×10^−2 m³/s.
Corrigé (pour toi seulement) : DV = SA·vA = π(dA/2)²·vA = π×(27,5×10^−3)²×5,6 ≈ 1,3×10^−2 m³/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : SA = π(dA/2)².
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : DV ≈ 1,3×10^−2 m³/s (mm convertis).

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q6__001`
Question Q6 (0,5 pt) : Par la conservation du débit, montrer que vB = 16 m/s.
Corrigé (pour toi seulement) : SA·vA = SB·vB ⇒ vB = vA·(dA/dB)² = 5,6×(55/33)² ≈ 16 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB = vA·(dA/dB)².
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ≈ 16 m/s.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q7__000`
Question Q7 (0,25 pt) : Nommer le phénomène observé en B responsable de l'aspiration de l'air.
Corrigé (pour toi seulement) : Effet Venturi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Effet Venturi.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q7__001`
Question Q7 (0,25 pt) : Nommer le phénomène observé en B responsable de l'aspiration de l'air.
Corrigé (pour toi seulement) : Effet Venturi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Effet Venturi.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__000`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Bernoulli écrit entre A et B, avec zA = zB.
    → à la place, l'élève commet cette erreur : Ne justifie pas la suppression des termes ρgz.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q8__001`
Question Q8 (0,5 pt) : Montrer que Δp = pB − pA = ½ρ(vA² − vB²).
Corrigé (pour toi seulement) : Bernoulli entre A et B : pA + ½ρvA² + ρgzA = pB + ½ρvB² + ρgzB ; conduite horizontale zA = zB ⇒ pB − pA = ½ρ(vA² − vB²).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Bernoulli écrit entre A et B, avec zA = zB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isolement correct de pB − pA.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__000`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −1,1×10^5 Pa.
    → à la place, l'élève commet cette erreur : Oublie le ½ (−2,2×10^5 Pa).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

### Fiche `traitement-des-eaux-d-un-bassin-d-orage__Q9__001`
Question Q9 (0,5 pt) : Calculer Δp. Commenter.
Corrigé (pour toi seulement) : Δp = ½×1,00×10^3×(5,6² − 16²) ≈ −1,1×10^5 Pa : forte chute de pression qui aspire l'air (effet Venturi) ; valeur peu réaliste (pression négative), le modèle atteint ses limites.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −1,1×10^5 Pa.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Interprétation : chute de pression, aspiration de l'air.

---
## Exercice : Un parfum de rose
Contexte et données : Géraniol G (alcool, groupe hydroxyle entouré sur la représentation) et éthanoate de géranyle EG (ester). Table IR : O–H alcool 3 200–3 700 cm^−1 (forte) ; O–H acide 2 500–3 200 (très large) ; C–H 2 800–3 300 ; C=O 1 700–1 800 (forte, fine). Figure 1 : spectre avec une bande forte et fine vers 1 740 cm^−1 et aucune bande large entre 3 200 et 3 700 cm^−1. MG = 154,25 g/mol ; MEG = 196,29 g/mol ; densités : solution d'acide ≈ 1,0 ; géraniol 0,89 ; EG 0,92. Mécanisme en 5 étapes : H+ consommé à l'étape 1 et régénéré à l'étape 5 ; l'étape 4 libère une espèce A. Protocole : VA = 50 mL d'acide éthanoïque à CA = 1,0 mol/L + mG = 7,7 g de géraniol, deux gouttes d'acide sulfurique, chauffage à 55 °C pendant 2 h, puis séparation des phases dans une ampoule à décanter. Titrage de l'acide restant dans la phase aqueuse par la soude CB = 1,0 mol/L : VE = 32,8 mL (méthode des tangentes). Parfum : dose sans risque < 17,75 mg de géraniol par kg ; 0,001 % en masse de géraniol ; 0,15 mL par pulvérisation ; densité du parfum 0,84 ; personne de 65 kg.

### Fiche `un-parfum-de-rose__Q10__000`
Question Q10 (0,25 pt) : Déterminer le rendement de l'estérification.
Corrigé (pour toi seulement) : Acide consommé = 5,0×10^−2 − 3,3×10^−2 = 1,7×10^−2 mol = n(ester) ; n max = 5,0×10^−2 mol ; rendement ≈ 34 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ≈ 34 % (acide consommé / n max).
    → à la place, l'élève commet cette erreur : Calcule 3,3/5,0 = 66 % (utilise l'acide restant).

### Fiche `un-parfum-de-rose__Q11__000`
Question Q11 (0,75 pt) : Déterminer le nombre maximal de pulvérisations sans danger pour une personne de 65 kg. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Dose maximale : 65×17,75 ≈ 1,15×10^3 mg = 1,15 g. Masse de parfum par pulvérisation : 0,84×1,00×0,15 ≈ 0,126 g ; géraniol : 0,001 % × 0,126 g ≈ 1,26×10^−6 g. N = 1,15/1,26×10^−6 ≈ 9×10^5 pulvérisations : valeur énorme, aucun risque en usage normal.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Dose maximale ≈ 1,15 g.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Géraniol par pulvérisation ≈ 1,3×10^−6 g (densité et pourcentage utilisés).
    → à la place, l'élève commet cette erreur : Utilise 0,001 au lieu de 0,001 % (facteur 100).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : N ≈ 9×10^5 et commentaire.
    → à la place, l'élève commet cette erreur : Pas de commentaire.

### Fiche `un-parfum-de-rose__Q1__000`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle, famille des alcools.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q1__001`
Question Q1 (0,5 pt) : Nommer le groupe caractéristique entouré sur le géraniol ; identifier les familles du géraniol et de l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Groupe hydroxyle ; géraniol : alcool ; éthanoate de géranyle : ester.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Groupe hydroxyle, famille des alcools.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle : ester.

### Fiche `un-parfum-de-rose__Q2__000`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q2__001`
Question Q2 (0,5 pt) : Attribuer, en justifiant, le spectre IR de la figure 1 au géraniol ou à l'éthanoate de géranyle.
Corrigé (pour toi seulement) : Bande forte et fine vers 1 740 cm^−1 (C=O d'ester) et absence de bande O–H d'alcool (3 200–3 700) : c'est l'éthanoate de géranyle.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Présence de la bande C=O vers 1 740 cm^−1 et absence de bande O–H.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Éthanoate de géranyle.

### Fiche `un-parfum-de-rose__Q3__000`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Définition : accélère la réaction, régénéré, absent du bilan.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q3__001`
Question Q3 (0,5 pt) : Rappeler la définition d'un catalyseur et identifier le catalyseur de l'estérification.
Corrigé (pour toi seulement) : Espèce qui accélère la réaction, consommée puis régénérée au cours du mécanisme, absente du bilan. Ici H+ : consommé à l'étape 1, régénéré à l'étape 5.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Définition : accélère la réaction, régénéré, absent du bilan.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : H+ (consommé à l'étape 1, régénéré à l'étape 5).

### Fiche `un-parfum-de-rose__Q5__000`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A = H2O et équation correcte.

### Fiche `un-parfum-de-rose__Q5__001`
Question Q5 (0,25 pt) : Donner la formule brute de A (étape 4) puis l'équation de l'estérification.
Corrigé (pour toi seulement) : A = H2O ; CH3CO2H + R–OH ⇄ CH3COO–R + H2O.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A = H2O et équation correcte.
    → à la place, l'élève commet cette erreur : Coefficients stœchiométriques faux.

### Fiche `un-parfum-de-rose__Q6__000`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Accélérer la réaction (facteur cinétique).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `un-parfum-de-rose__Q6__001`
Question Q6 (0,25 pt) : Indiquer l'intérêt de chauffer le mélange.
Corrigé (pour toi seulement) : La température est un facteur cinétique : la transformation est plus rapide.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Accélérer la réaction (facteur cinétique).

### Fiche `un-parfum-de-rose__Q7__000`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison des densités.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q7__001`
Question Q7 (0,5 pt) : Indiquer, en justifiant, la position relative et le contenu des phases dans l'ampoule à décanter.
Corrigé (pour toi seulement) : Phase organique (ester + géraniol restant, densité entre 0,89 et 0,92) au-dessus ; phase aqueuse (acide restant, d ≈ 1,0) en dessous.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison des densités.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Phase organique en haut, phase aqueuse en bas, contenus précisés.

### Fiche `un-parfum-de-rose__Q8__000`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q8__001`
Question Q8 (0,5 pt) : Vérifier que l'acide éthanoïque et le géraniol sont introduits dans les proportions stœchiométriques.
Corrigé (pour toi seulement) : n(acide) = CA·VA = 1,0×50×10^−3 = 5,0×10^−2 mol ; n(G) = 7,7/154,25 ≈ 5,0×10^−2 mol ; stœchiométrie 1:1, donc proportions stœchiométriques.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(acide) = 5,0×10^−2 mol.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : n(G) = 5,0×10^−2 mol et conclusion avec la stœchiométrie 1:1.

### Fiche `un-parfum-de-rose__Q9__000`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Équation support correcte.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).

### Fiche `un-parfum-de-rose__Q9__001`
Question Q9 (0,5 pt) : Écrire l'équation support du titrage et déterminer la quantité d'acide éthanoïque restant (VE = 32,8 mL).
Corrigé (pour toi seulement) : CH3CO2H + HO− → CH3CO2− + H2O. À l'équivalence : n = CB·VE = 1,0×32,8×10^−3 ≈ 3,3×10^−2 mol.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Équation support correcte.
    → à la place, l'élève commet cette erreur : Fait titrer l'ester par la soude.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : n = CB·VE ≈ 3,3×10^−2 mol.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

---
## Exercice : Une batterie comestible
Contexte et données : Pile comestible : électrode CA/R recouverte de 0,75 mg de riboflavine R (C17H20N4O6, M = 376,36 g/mol ; couple C17H18N4O6/C17H20N4O6) et électrode CA/Q recouverte de 0,60 mg de quercétine Q (C15H10O7, M = 302,24 g/mol ; couple C15H10O7/C15H12O7). Séparateur : film d'algue Nori imbibé d'une solution d'hydrogénosulfate de sodium. Fonctionnement : 0,65 V, 48 µA pendant Δt = 12 min. NA = 6,02×10^23 mol^−1 ; e = 1,6×10^−19 C ; F = 96 500 C/mol. À l'électrode de quercétine : C15H10O7 + 2H+ + 2e− = C15H12O7. Figure 2 : courbe a croissante, courbe b décroissante (tension en fonction du temps). Figure 3 : capacité de la pile comestible ≈ 10 µAh. Figure 4 : pile NiMH de 1,2 V et 0,048 Wh.

### Fiche `une-batterie-comestible__Q1__000`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Riboflavine identifiée comme réducteur du couple.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q1__001`
Question Q1 (0,5 pt) : Écrire la demi-équation de la transformation de la riboflavine lors du fonctionnement de la pile.
Corrigé (pour toi seulement) : La riboflavine C17H20N4O6 est le réducteur du couple : C17H20N4O6 → C17H18N4O6 + 2H+ + 2e−.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Riboflavine identifiée comme réducteur du couple.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Demi-équation équilibrée (2H+ et 2e− du côté des produits).

### Fiche `une-batterie-comestible__Q2__000`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Oxydation = perte d'électrons.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La riboflavine subit une oxydation.

### Fiche `une-batterie-comestible__Q2__001`
Question Q2 (0,5 pt) : En déduire si la riboflavine subit une oxydation ou une réduction. Justifier.
Corrigé (pour toi seulement) : Elle cède des électrons : c'est un réducteur qui subit une oxydation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Oxydation = perte d'électrons.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La riboflavine subit une oxydation.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `une-batterie-comestible__Q4__000`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électroneutralité / séparation des réactifs.

### Fiche `une-batterie-comestible__Q4__001`
Question Q4 (0,5 pt) : Indiquer le rôle du film d'algue Nori imbibé de solution électrolytique.
Corrigé (pour toi seulement) : Rôle de pont salin : il ferme le circuit (conduction ionique) et maintient l'électroneutralité ; il sépare l'oxydant et le réducteur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Assure la circulation des ions (ferme le circuit).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Électroneutralité / séparation des réactifs.
