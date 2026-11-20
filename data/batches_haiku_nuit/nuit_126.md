# Lot 126 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_126.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Mostiglass, le vitrage moustiquaire rafraîchissant
Contexte et données : Vitrage perforé de fentes. Partie 1, diffraction par une fente de largeur ℓ : D = 3,00 m (u(D) = 0,01 m), λ = 650 nm, largeur de la tache centrale d = 6,0 mm (u(d) = 0,5 mm) ; θ = demi-angle de la tache centrale. Compatibilité : quotient |x − xref|/u(x) ; u(ℓ) = ℓ·√((u(d)/d)² + (u(D)/D)²) ; valeur de référence ℓ = 0,55 mm. Partie 2, effet Venturi : tunnel d'air chaud. Figure 5a (sans Mostiglass) : en régime permanent, T1 ≈ T2. Figure 5b (avec Mostiglass) : T1 ≈ 32 °C, T2 ≈ 27 °C. Données : v1 = 2,0 m/s ; ρair = 1,2 kg/m³ ; section du tunnel S0 = 4,0×10^−2 m² ; SA = 1,8×10^−3 m² (entrée des fentes) ; SB = 0,95×10^−3 m² (sortie) ; Dv = v·S ; Bernoulli horizontal : ½ρvA² + pA = ½ρvB² + pB ; T(K) = T(°C) + 273 ; ΔT/T = Δp/p avec T = température d'entrée en K et pA = 1,01×10^5 Pa.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__014`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 (ou seuil usuel) : compatible.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__015`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 (ou seuil usuel) : compatible.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__016`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.
    → à la place, l'élève commet cette erreur : Compare le quotient à 1.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__017`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.
    → à la place, l'élève commet cette erreur : Conclut à l'incompatibilité car 0,65 ≠ 0,55.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__002`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Ne conclut pas.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__003`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La Mostiglass rafraîchit l'air : intérêt confirmé.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__004`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__005`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La Mostiglass rafraîchit l'air : intérêt confirmé.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__006`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
    → à la place, l'élève commet cette erreur : N'exploite pas le document fourni et répond « de tête ».
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__007`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La Mostiglass rafraîchit l'air : intérêt confirmé.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__008`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__009`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Ne conclut pas.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__010`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
    → à la place, l'élève commet cette erreur : Lit les températures pendant le régime transitoire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__011`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Ne conclut pas.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__012`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La Mostiglass rafraîchit l'air : intérêt confirmé.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__013`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La Mostiglass rafraîchit l'air : intérêt confirmé.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__014`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : La Mostiglass rafraîchit l'air : intérêt confirmé.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__015`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
    → à la place, l'élève commet cette erreur : Lit les températures pendant le régime transitoire.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Ne conclut pas.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__016`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q6__017`
Question Q6 (0,5 pt) : Évaluer la différence de température en régime permanent dans les deux études et confirmer l'intérêt de la Mostiglass.
Corrigé (pour toi seulement) : Sans Mostiglass : différence quasi nulle. Avec : T1 ≈ 32 °C et T2 ≈ 27 °C, soit environ 5 °C de baisse : l'air est rafraîchi.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Écarts lus : ≈ 0 sans, ≈ 5 °C avec.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : La Mostiglass rafraîchit l'air : intérêt confirmé.
    → à la place, l'élève commet cette erreur : Ne conclut pas.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__002`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__003`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S1 = v2·S2.
    → à la place, l'élève commet cette erreur : Écrit v1/S1 = v2/S2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Section constante S0, donc v1 = v2.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__004`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S1 = v2·S2.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Section constante S0, donc v1 = v2.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__005`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Section constante S0, donc v1 = v2.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__006`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Section constante S0, donc v1 = v2.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__007`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Invoque Bernoulli au lieu du débit.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__008`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Section constante S0, donc v1 = v2.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__009`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Invoque Bernoulli au lieu du débit.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__010`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S1 = v2·S2.
    → à la place, l'élève commet cette erreur : Écrit v1/S1 = v2/S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__011`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S1 = v2·S2.
    → à la place, l'élève commet cette erreur : Écrit v1/S1 = v2/S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Invoque Bernoulli au lieu du débit.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__012`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Invoque Bernoulli au lieu du débit.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__013`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S1 = v2·S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Invoque Bernoulli au lieu du débit.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__014`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S1 = v2·S2.
    → à la place, l'élève commet cette erreur : Écrit v1/S1 = v2/S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Invoque Bernoulli au lieu du débit.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__015`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S1 = v2·S2.
    → à la place, l'élève commet cette erreur : Écrit v1/S1 = v2/S2.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Section constante S0, donc v1 = v2.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__016`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S1 = v2·S2.
    → à la place, l'élève commet cette erreur : Écrit v1/S1 = v2/S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.
    → à la place, l'élève commet cette erreur : Invoque Bernoulli au lieu du débit.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q7__017`
Question Q7 (0,5 pt) : Justifier, par la conservation du débit volumique, que v1 = v2.
Corrigé (pour toi seulement) : Dv = v1·S1 = v2·S2 ; la section du tunnel est constante (S1 = S2 = S0) donc v1 = v2.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S1 = v2·S2.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Section constante S0, donc v1 = v2.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__002`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S0 = vA·SA = vB·SB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA ≈ 44 m/s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB ≈ 84 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 sur SB.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__003`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S0 = vA·SA = vB·SB.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA ≈ 44 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB ≈ 84 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 sur SB.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__004`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S0 = vA·SA = vB·SB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__005`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Rapport des sections inversé (vitesses < 2 m/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__006`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA ≈ 44 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB ≈ 84 m/s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__007`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Rapport des sections inversé (vitesses < 2 m/s).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__008`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__009`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Rapport des sections inversé (vitesses < 2 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA ≈ 44 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB ≈ 84 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 sur SB.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__010`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__011`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S0 = vA·SA = vB·SB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__012`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S0 = vA·SA = vB·SB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB ≈ 84 m/s.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__013`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__014`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S0 = vA·SA = vB·SB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__015`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Rapport des sections inversé (vitesses < 2 m/s).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA ≈ 44 m/s.
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vB ≈ 84 m/s.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
