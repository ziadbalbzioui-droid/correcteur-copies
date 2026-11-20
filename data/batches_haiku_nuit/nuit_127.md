# Lot 127 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_127.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__016`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : v1·S0 = vA·SA = vB·SB.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vA ≈ 44 m/s.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q8__017`
Question Q8 (0,75 pt) : Calculer vA et vB par la conservation du débit volumique.
Corrigé (pour toi seulement) : v1·S0 = vA·SA = vB·SB ⇒ vA = 2,0×4,0×10^−2/1,8×10^−3 ≈ 44 m/s ; vB = 2,0×4,0×10^−2/0,95×10^−3 ≈ 84 m/s.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : v1·S0 = vA·SA = vB·SB.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : vA ≈ 44 m/s.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : vB ≈ 84 m/s.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__002`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__003`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp = ½ρ(vA² − vB²).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
    → à la place, l'élève commet cette erreur : Signe positif, conclut à une hausse de pression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T d'entrée convertie en K (≈ 305 K).
    → à la place, l'élève commet cette erreur : Utilise T = 32 (°C) dans ΔT/T.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 5 °C et critique des hypothèses.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__004`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__005`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT ≈ −9 K.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__006`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp = ½ρ(vA² − vB²).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T d'entrée convertie en K (≈ 305 K).
    → à la place, l'élève commet cette erreur : Utilise T = 32 (°C) dans ΔT/T.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__007`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__008`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 5 °C et critique des hypothèses.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec l'expérience.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__009`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp = ½ρ(vA² − vB²).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
    → à la place, l'élève commet cette erreur : Signe positif, conclut à une hausse de pression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT ≈ −9 K.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 5 °C et critique des hypothèses.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__010`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
    → à la place, l'élève commet cette erreur : Signe positif, conclut à une hausse de pression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T d'entrée convertie en K (≈ 305 K).
    → à la place, l'élève commet cette erreur : Utilise T = 32 (°C) dans ΔT/T.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT ≈ −9 K.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 5 °C et critique des hypothèses.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec l'expérience.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__011`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__012`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__013`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp = ½ρ(vA² − vB²).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
    → à la place, l'élève commet cette erreur : Signe positif, conclut à une hausse de pression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T d'entrée convertie en K (≈ 305 K).
    → à la place, l'élève commet cette erreur : Utilise T = 32 (°C) dans ΔT/T.
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 5 °C et critique des hypothèses.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__014`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp = ½ρ(vA² − vB²).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
    → à la place, l'élève commet cette erreur : Signe positif, conclut à une hausse de pression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T d'entrée convertie en K (≈ 305 K).
    → à la place, l'élève commet cette erreur : Utilise T = 32 (°C) dans ΔT/T.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT ≈ −9 K.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison aux 5 °C et critique des hypothèses.
    → à la place, l'élève commet cette erreur : Pas de comparaison avec l'expérience.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__015`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp = ½ρ(vA² − vB²).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : T d'entrée convertie en K (≈ 305 K).
    → à la place, l'élève commet cette erreur : Utilise T = 32 (°C) dans ΔT/T.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔT ≈ −9 K.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__016`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q9__017`
Question Q9 (1,25 pt) : Montrer, avec Bernoulli, que la Mostiglass provoque un effet Venturi ; évaluer l'ordre de grandeur de la baisse de température et comparer à l'expérience. Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Δp = pB − pA = ½ρ(vA² − vB²) = ½×1,2×(44² − 84²) ≈ −3,1×10^3 Pa < 0 : chute de pression, effet Venturi. ΔT = T·Δp/pA = 305×(−3,1×10^3)/1,01×10^5 ≈ −9 K. Baisse prévue ≈ 9 °C > 5 °C mesurés : modèle trop idéal (air ni parfait ni incompressible, pertes).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp = ½ρ(vA² − vB²).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Δp ≈ −3×10^3 Pa, signe négatif interprété (effet Venturi).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : T d'entrée convertie en K (≈ 305 K).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔT ≈ −9 K.
- C5 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison aux 5 °C et critique des hypothèses.

---
## Exercice : Mouvement sur un plan incliné
Contexte et données : Mobile sur un plan incliné à θ = 30°, mouvement rectiligne selon Ox (axe le long du plan), référentiel terrestre galiléen, départ de O sans vitesse ; frottements non pris en compte dans le modèle. m = 0,275 kg ; g = 9,80 m/s². Modèle : ax = 4,92 m/s², ay = 0 ; vx = ax·t ; x = ½·ax·t². Mesures : figure 3a, x(0,3 s) ≈ 0,18 m ; figure 3b, v(t) est une droite passant par l'origine, avec v ≈ 1,9 m/s à t = 0,40 s.

### Fiche `mouvement-sur-un-plan-incline__Q2__002`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΣF = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit ΣF = m·v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : référentiel galiléen.
    → à la place, l'élève commet cette erreur : Réponse vague et creuse (« c'est un phénomène physique ») sans contenu exploitable.

### Fiche `mouvement-sur-un-plan-incline__Q2__003`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΣF = m·a (vecteurs).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__004`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΣF = m·a (vecteurs).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__005`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΣF = m·a (vecteurs).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__006`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΣF = m·a (vecteurs).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__007`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΣF = m·a (vecteurs).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__008`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΣF = m·a (vecteurs).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__009`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΣF = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit ΣF = m·v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__010`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΣF = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit ΣF = m·v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : référentiel galiléen.
    → à la place, l'élève commet cette erreur : Oublie le référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__011`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΣF = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit ΣF = m·v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__012`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΣF = m·a (vecteurs).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__013`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΣF = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit ΣF = m·v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__014`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΣF = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit ΣF = m·v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : référentiel galiléen.
    → à la place, l'élève commet cette erreur : Confusion avec une notion voisine du programme (mauvais terme employé).

### Fiche `mouvement-sur-un-plan-incline__Q2__015`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΣF = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit ΣF = m·v.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : référentiel galiléen.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.

### Fiche `mouvement-sur-un-plan-incline__Q2__016`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΣF = m·a (vecteurs).
    → à la place, l'élève commet cette erreur : Écrit ΣF = m·v.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Condition : référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q2__017`
Question Q2 (0,5 pt) : Écrire la deuxième loi de Newton.
Corrigé (pour toi seulement) : Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse : ΣF = m·a.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΣF = m·a (vecteurs).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Condition : référentiel galiléen.
    → à la place, l'élève commet cette erreur : Oublie le référentiel galiléen.

### Fiche `mouvement-sur-un-plan-incline__Q3__002`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Résultante portée par Ox.
    → à la place, l'élève commet cette erreur : Conclut que la résultante est verticale.

### Fiche `mouvement-sur-un-plan-incline__Q3__003`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection de la 2e loi de Newton sur Oy.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Résultante portée par Ox.

### Fiche `mouvement-sur-un-plan-incline__Q3__004`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection de la 2e loi de Newton sur Oy.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Résultante portée par Ox.

### Fiche `mouvement-sur-un-plan-incline__Q3__005`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Résultante portée par Ox.
    → à la place, l'élève commet cette erreur : Conclut que la résultante est verticale.

### Fiche `mouvement-sur-un-plan-incline__Q3__006`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection de la 2e loi de Newton sur Oy.
    → à la place, l'élève commet cette erreur : Affirmation sans justification : la conclusion est donnée sans argument.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ay = 0 dans la modélisation.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Résultante portée par Ox.
    → à la place, l'élève commet cette erreur : Conclut que la résultante est verticale.

### Fiche `mouvement-sur-un-plan-incline__Q3__007`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ay = 0 dans la modélisation.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Résultante portée par Ox.
    → à la place, l'élève commet cette erreur : Conclut que la résultante est verticale.

### Fiche `mouvement-sur-un-plan-incline__Q3__008`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection de la 2e loi de Newton sur Oy.
    → à la place, l'élève commet cette erreur : Justifie par « le mobile descend » sans utiliser la loi.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ay = 0 dans la modélisation.
    → à la place, l'élève commet cette erreur : Lit la mauvaise grandeur sur le document (abscisse au lieu d'ordonnée, mauvaise courbe).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Résultante portée par Ox.
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `mouvement-sur-un-plan-incline__Q3__009`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Résultante portée par Ox.
    → à la place, l'élève commet cette erreur : Conclut que la résultante est verticale.

### Fiche `mouvement-sur-un-plan-incline__Q3__010`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Résultante portée par Ox.

### Fiche `mouvement-sur-un-plan-incline__Q3__011`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ay = 0 dans la modélisation.
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Résultante portée par Ox.

### Fiche `mouvement-sur-un-plan-incline__Q3__012`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Résultante portée par Ox.

### Fiche `mouvement-sur-un-plan-incline__Q3__013`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Résultante portée par Ox.

### Fiche `mouvement-sur-un-plan-incline__Q3__014`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ay = 0 dans la modélisation.
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Résultante portée par Ox.

### Fiche `mouvement-sur-un-plan-incline__Q3__015`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection de la 2e loi de Newton sur Oy.
    → à la place, l'élève commet cette erreur : Justifie par « le mobile descend » sans utiliser la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Résultante portée par Ox.

### Fiche `mouvement-sur-un-plan-incline__Q3__016`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Projection de la 2e loi de Newton sur Oy.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Résultante portée par Ox.
    → à la place, l'élève commet cette erreur : Conclut que la résultante est verticale.

### Fiche `mouvement-sur-un-plan-incline__Q3__017`
Question Q3 (0,75 pt) : En exploitant la modélisation, justifier que la résultante des forces est dirigée selon Ox.
Corrigé (pour toi seulement) : Selon Oy : ΣFy = m·ay = 0, donc la résultante n'a pas de composante sur Oy ; elle est portée par Ox (ax = 4,92 m/s² ≠ 0).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Projection de la 2e loi de Newton sur Oy.
    → à la place, l'élève commet cette erreur : Justifie par « le mobile descend » sans utiliser la loi.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ay = 0 dans la modélisation.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Résultante portée par Ox.
    → à la place, l'élève commet cette erreur : Conclut que la résultante est verticale.
