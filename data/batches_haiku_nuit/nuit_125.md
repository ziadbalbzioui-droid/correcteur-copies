# Lot 125 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_125.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__012`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ en radians (ou les unités de λ et ℓ précisées).
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__013`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ en radians (ou les unités de λ et ℓ précisées).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__014`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ = λ/ℓ.
    → à la place, l'élève commet cette erreur : θ = ℓ/λ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ en radians (ou les unités de λ et ℓ précisées).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__015`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ = λ/ℓ.
    → à la place, l'élève commet cette erreur : θ = ℓ/λ.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ en radians (ou les unités de λ et ℓ précisées).
    → à la place, l'élève commet cette erreur : θ exprimé en degrés.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__016`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ en radians (ou les unités de λ et ℓ précisées).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q2__017`
Question Q2 (0,5 pt) : Donner la relation entre l'angle de diffraction θ, la longueur d'onde λ et la largeur de la fente ℓ.
Corrigé (pour toi seulement) : θ = λ/ℓ (θ en radians).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ = λ/ℓ.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ en radians (ou les unités de λ et ℓ précisées).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__002`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Utilise d au lieu de d/2 (obtient ℓ = λD/d).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__003`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Utilise d au lieu de d/2 (obtient ℓ = λD/d).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__004`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tan θ = (d/2)/D dans le triangle rectangle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ ≈ d/(2D).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__005`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tan θ = (d/2)/D dans le triangle rectangle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__006`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tan θ = (d/2)/D dans le triangle rectangle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__007`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Utilise d au lieu de d/2 (obtient ℓ = λD/d).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ ≈ d/(2D).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__008`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Utilise d au lieu de d/2 (obtient ℓ = λD/d).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ ≈ d/(2D).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__009`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tan θ = (d/2)/D dans le triangle rectangle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.
    → à la place, l'élève commet cette erreur : Recopie la formule finale sans la déduire.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__010`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.
    → à la place, l'élève commet cette erreur : Recopie la formule finale sans la déduire.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__011`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tan θ = (d/2)/D dans le triangle rectangle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ ≈ d/(2D).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__012`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ ≈ d/(2D).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__013`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.
    → à la place, l'élève commet cette erreur : Recopie la formule finale sans la déduire.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__014`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ ≈ d/(2D).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__015`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Utilise d au lieu de d/2 (obtient ℓ = λD/d).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__016`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : tan θ = (d/2)/D dans le triangle rectangle.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q3__017`
Question Q3 (0,75 pt) : Établir, avec l'approximation tan θ ≈ θ, la relation entre θ, D et d. En déduire ℓ = 2λD/d.
Corrigé (pour toi seulement) : tan θ = (d/2)/D ≈ θ ⇒ θ = d/(2D). Avec θ = λ/ℓ : λ/ℓ = d/(2D) ⇒ ℓ = 2λD/d.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tan θ = (d/2)/D dans le triangle rectangle.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ ≈ d/(2D).
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Combinaison avec θ = λ/ℓ ⇒ ℓ = 2λD/d.
    → à la place, l'élève commet cette erreur : Recopie la formule finale sans la déduire.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__002`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ℓ ≈ 6,5×10^−4 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (nm, mm) et unité du résultat.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__003`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (0,33 mm).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__004`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (0,33 mm).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (nm, mm) et unité du résultat.
    → à la place, l'élève commet cette erreur : Oublie de convertir d en m.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__005`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ℓ ≈ 6,5×10^−4 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__006`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ℓ ≈ 6,5×10^−4 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__007`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ℓ ≈ 6,5×10^−4 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (nm, mm) et unité du résultat.
    → à la place, l'élève commet cette erreur : Oublie de convertir d en m.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__008`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (0,33 mm).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__009`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (0,33 mm).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (nm, mm) et unité du résultat.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__010`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__011`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (0,33 mm).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__012`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__013`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (0,33 mm).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (nm, mm) et unité du résultat.
    → à la place, l'élève commet cette erreur : Unité fausse ou incohérente avec la grandeur.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__014`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ℓ ≈ 6,5×10^−4 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__015`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ℓ ≈ 6,5×10^−4 m.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Conversions (nm, mm) et unité du résultat.
    → à la place, l'élève commet cette erreur : Oublie de convertir d en m.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__016`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ℓ ≈ 6,5×10^−4 m.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q4__017`
Question Q4 (0,5 pt) : En déduire la valeur de la largeur ℓ de la fente.
Corrigé (pour toi seulement) : ℓ = 2×650×10^−9×3,00/6,0×10^−3 = 6,5×10^−4 m = 0,65 mm.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ℓ ≈ 6,5×10^−4 m.
    → à la place, l'élève commet cette erreur : Oublie le facteur 2 (0,33 mm).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Conversions (nm, mm) et unité du résultat.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__002`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.
    → à la place, l'élève commet cette erreur : Compare le quotient à 1.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__003`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.
    → à la place, l'élève commet cette erreur : Commentaire hors sujet.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__004`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.
    → à la place, l'élève commet cette erreur : Compare le quotient à 1.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__005`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 (ou seuil usuel) : compatible.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__006`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.
    → à la place, l'élève commet cette erreur : Compare le quotient à 1.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__007`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 (ou seuil usuel) : compatible.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__008`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__009`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 (ou seuil usuel) : compatible.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__010`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 (ou seuil usuel) : compatible.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__011`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
    → à la place, l'élève commet cette erreur : Mélange mm et m dans les rapports.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.
    → à la place, l'élève commet cette erreur : Conclut à l'incompatibilité car 0,65 ≠ 0,55.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__012`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
    → à la place, l'élève commet cette erreur : Calcul juste mais sur une expression fausse (report d'erreur).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Comparaison à 2 (ou seuil usuel) : compatible.

### Fiche `mostiglass-le-vitrage-moustiquaire-rafraichissant__Q5__013`
Question Q5 (0,75 pt) : Calculer u(ℓ). Vérifier que la mesure est compatible avec la valeur de référence ℓ = 0,55 mm.
Corrigé (pour toi seulement) : u(ℓ) = 0,65×√((0,5/6,0)² + (0,01/3,00)²) ≈ 0,06 mm. z = |0,65 − 0,55|/0,06 ≈ 1,7 < 2 : compatible.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : u(ℓ) ≈ 0,06 mm (1 chiffre significatif, arrondi par excès).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Quotient |ℓ − ℓref|/u(ℓ) ≈ 1,7.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Comparaison à 2 (ou seuil usuel) : compatible.
