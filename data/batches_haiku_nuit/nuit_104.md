# Lot 104 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_104.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : Le réfrigérateur
Contexte et données : Partie 1 : bouteille d'eau S, VS = 1,5 L, ρS = 1,00 kg/L, cS = 4,18×10^3 J·K^−1·kg^−1, θidéale = 16 °C. Loi de Newton : Φ = α·(θréfri − θ(t)) reçu par S, α = 0,50 W/K. Modèle : θ(t) = A·e^(−t/τ) + B. Lectures sur la figure 1 : θ(0) ≈ 20,5 °C, asymptote ≈ 7,0 °C, la tangente à l'origine coupe l'asymptote à t ≈ 12×10^3 s. Équation différentielle : dθ/dt + θ/τ = θréfri/τ, avec τ = ρS·VS·cS/α. Solution : θ(t) = (θ0 − θréfri)·e^(−t/τ) + θréfri, avec θ0 = 20,4 °C et θréfri = 6,8 °C. Partie 2 : air assimilé à un gaz parfait, PV = nRT, R = 8,314 J·K^−1·mol^−1, Vréfri = 0,15 m³, Tamb = 293 K, Pamb = 1 009,1×10^2 Pa, g = 9,8 N/kg ; porte fermée : système fermé ; température stabilisée à 277 K ; pression réellement mesurée à 277 K ≈ 1 009,1×10^2 Pa. Figure 2 : 3 s après la fermeture, Pintérieure ≈ 1 008,55×10^2 Pa. Porte assimilée à une plaque de surface 1,2 m².

### Fiche `le-refrigerateur__Q2__002`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert spontané du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).

### Fiche `le-refrigerateur__Q2__003`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Aucune justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).

### Fiche `le-refrigerateur__Q2__004`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert spontané du chaud vers le froid.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).
    → à la place, l'élève commet cette erreur : Dit que le froid entre dans la bouteille.

### Fiche `le-refrigerateur__Q2__005`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert spontané du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).

### Fiche `le-refrigerateur__Q2__006`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert spontané du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).

### Fiche `le-refrigerateur__Q2__007`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Aucune justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).
    → à la place, l'élève commet cette erreur : Dit que le froid entre dans la bouteille.

### Fiche `le-refrigerateur__Q2__008`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).
    → à la place, l'élève commet cette erreur : Dit que le froid entre dans la bouteille.

### Fiche `le-refrigerateur__Q2__009`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Aucune justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).
    → à la place, l'élève commet cette erreur : Pas de conclusion ni de commentaire alors que la question le demande.

### Fiche `le-refrigerateur__Q2__010`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert spontané du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).

### Fiche `le-refrigerateur__Q2__011`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Aucune justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).
    → à la place, l'élève commet cette erreur : Comparaison absente : donne un résultat sans le comparer à la référence demandée.

### Fiche `le-refrigerateur__Q2__012`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert spontané du chaud vers le froid.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).
    → à la place, l'élève commet cette erreur : Dit que le froid entre dans la bouteille.

### Fiche `le-refrigerateur__Q2__013`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Aucune justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).

### Fiche `le-refrigerateur__Q2__014`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Aucune justification.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).
    → à la place, l'élève commet cette erreur : Dit que le froid entre dans la bouteille.

### Fiche `le-refrigerateur__Q2__015`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Aucune justification.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).

### Fiche `le-refrigerateur__Q2__016`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Transfert spontané du chaud vers le froid.
    → à la place, l'élève commet cette erreur : Réponse de cours récitée mais qui ne répond pas à la question posée.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).
    → à la place, l'élève commet cette erreur : Dit que le froid entre dans la bouteille.

### Fiche `le-refrigerateur__Q2__017`
Question Q2 (0,5 pt) : Indiquer, en justifiant, le sens du transfert thermique Q.
Corrigé (pour toi seulement) : La bouteille est plus chaude que l'air du réfrigérateur ; le transfert se fait spontanément du corps chaud vers le corps froid : de la bouteille vers l'air intérieur.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Transfert spontané du chaud vers le froid.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : De la bouteille vers l'air du réfrigérateur (Q < 0 pour S).

### Fiche `le-refrigerateur__Q3__002`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
    → à la place, l'élève commet cette erreur : Écrit θ(0) = A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A ≈ 13,5 °C, unités précisées.
    → à la place, l'élève commet cette erreur : Oublie les unités.

### Fiche `le-refrigerateur__Q3__003`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ(0) = A + B et limite B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B ≈ 7,0 °C (asymptote).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A ≈ 13,5 °C, unités précisées.
    → à la place, l'élève commet cette erreur : Oublie les unités.

### Fiche `le-refrigerateur__Q3__004`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
    → à la place, l'élève commet cette erreur : Écrit θ(0) = A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q3__005`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).; Phrases incomplètes, style télégraphique.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ(0) = A + B et limite B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q3__006`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ(0) = A + B et limite B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q3__007`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ(0) = A + B et limite B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q3__008`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ(0) = A + B et limite B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q3__009`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
    → à la place, l'élève commet cette erreur : Écrit θ(0) = A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A ≈ 13,5 °C, unités précisées.
    → à la place, l'élève commet cette erreur : Oublie les unités.

### Fiche `le-refrigerateur__Q3__010`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q3__011`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q3__012`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ(0) = A + B et limite B.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q3__013`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
    → à la place, l'élève commet cette erreur : Écrit θ(0) = A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B ≈ 7,0 °C (asymptote).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q3__014`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : θ(0) = A + B et limite B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B ≈ 7,0 °C (asymptote).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A ≈ 13,5 °C, unités précisées.
    → à la place, l'élève commet cette erreur : Donne A = 20,5 °C.

### Fiche `le-refrigerateur__Q3__015`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
    → à la place, l'élève commet cette erreur : Écrit θ(0) = A.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B ≈ 7,0 °C (asymptote).
    → à la place, l'élève commet cette erreur : Information du document mal interprétée.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A ≈ 13,5 °C, unités précisées.
    → à la place, l'élève commet cette erreur : Oublie les unités.

### Fiche `le-refrigerateur__Q3__016`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
    → à la place, l'élève commet cette erreur : Écrit θ(0) = A.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A ≈ 13,5 °C, unités précisées.
    → à la place, l'élève commet cette erreur : Donne A = 20,5 °C.

### Fiche `le-refrigerateur__Q3__017`
Question Q3 (0,75 pt) : Exprimer θ(0) et la limite de θ(t) quand t → +∞ en fonction de A et B ; en déduire A et B avec leurs unités (figure 1).
Corrigé (pour toi seulement) : θ(0) = A + B ; limite = B. Lecture : B ≈ 7,0 °C et A + B ≈ 20,5 °C donc A ≈ 13,5 °C.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 2 à 15 mots.
Situation : L'élève écrit une ou deux lignes au plus (une formule de départ FAUSSE, une phrase inachevée sans contenu juste) puis abandonne, ou écrit qu'il ne sait pas. Aucun critère n'est satisfait : pas de bonne formule, pas de bonne valeur lue, pas de bon résultat, même partiel.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : θ(0) = A + B et limite B.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : B ≈ 7,0 °C (asymptote).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : A ≈ 13,5 °C, unités précisées.

### Fiche `le-refrigerateur__Q5__002`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q, W = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Écrit Q = Φ/Δt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Erreur de signe : (θ − θréfri).

### Fiche `le-refrigerateur__Q5__003`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Mélange de valeurs numériques et de lettres sans expression littérale finale.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Erreur de signe : (θ − θréfri).

### Fiche `le-refrigerateur__Q5__004`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation finale correcte.

### Fiche `le-refrigerateur__Q5__005`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Écrit Q = Φ/Δt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Erreur de signe : (θ − θréfri).

### Fiche `le-refrigerateur__Q5__006`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q, W = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Écrit Q = Φ/Δt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation finale correcte.

### Fiche `le-refrigerateur__Q5__007`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation finale correcte.

### Fiche `le-refrigerateur__Q5__008`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Écrit Q = Φ/Δt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation finale correcte.

### Fiche `le-refrigerateur__Q5__009`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q, W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.

### Fiche `le-refrigerateur__Q5__010`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Écrit Q = Φ/Δt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-refrigerateur__Q5__011`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Écrit Q = Φ/Δt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).

### Fiche `le-refrigerateur__Q5__012`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Écrit Q = Φ/Δt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Erreur de signe : (θ − θréfri).

### Fiche `le-refrigerateur__Q5__013`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Ratures notées ~~mot barré~~.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Écrit Q = Φ/Δt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation finale correcte.

### Fiche `le-refrigerateur__Q5__014`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q, W = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Erreur de signe dans la manipulation algébrique.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Erreur de signe : (θ − θréfri).

### Fiche `le-refrigerateur__Q5__015`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.

### Fiche `le-refrigerateur__Q5__016`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Premier principe : ΔU = Q, W = 0.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Relation finale correcte.

### Fiche `le-refrigerateur__Q5__017`
Question Q5 (0,75 pt) : Appliquer le premier principe à S entre t et t + Δt pour exprimer θ(t+Δt) − θ(t) en fonction de Δt, ρS, VS, cS, α et (θréfri − θ(t)).
Corrigé (pour toi seulement) : ΔU = Q (W = 0) ; ΔU = ρS·VS·cS·Δθ ; Q = Φ·Δt = α·(θréfri − θ)·Δt ⇒ θ(t+Δt) − θ(t) = α·(θréfri − θ(t))·Δt/(ρS·VS·cS).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut écrire « je pense que » ou laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Premier principe : ΔU = Q, W = 0.
    → à la place, l'élève commet cette erreur : Justification circulaire : utilise le résultat à démontrer.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : ΔU = ρS·VS·cS·Δθ et Q = Φ·Δt.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Relation finale correcte.
    → à la place, l'élève commet cette erreur : Erreur de signe : (θ − θréfri).

### Fiche `le-refrigerateur__Q6__002`
Question Q6 (0,5 pt) : Établir l'expression de tidéale en fonction de τ, θ0, θréfri et θidéale.
Corrigé (pour toi seulement) : θidéale − θréfri = (θ0 − θréfri)·e^(−t/τ) ⇒ tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)).
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève répond juste mais par une méthode différente de celle du corrigé : tidéale = τ·ln((θ0 − θréfri)/(θidéale − θréfri)).. Tous les critères doivent être satisfaits par cette autre méthode.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Isoler l'exponentielle.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)).

### Fiche `le-refrigerateur__Q6__003`
Question Q6 (0,5 pt) : Établir l'expression de tidéale en fonction de τ, θ0, θréfri et θidéale.
Corrigé (pour toi seulement) : θidéale − θréfri = (θ0 − θréfri)·e^(−t/τ) ⇒ tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »), structure « on sait que… donc… ». — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Isoler l'exponentielle.
    → à la place, l'élève commet cette erreur : Oublie de soustraire θréfri.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : tidéale = −τ·ln((θidéale − θréfri)/(θ0 − θréfri)).
