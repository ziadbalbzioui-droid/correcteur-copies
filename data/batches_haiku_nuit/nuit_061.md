# Lot 061 — rédaction de copies d'élèves (physique-chimie, terminale)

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
Écris avec l'outil Write le fichier `data/copies_haiku/nuit_061.json` : une liste JSON (UTF-8, valide) avec un objet par fiche, dans l'ordre :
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
## Exercice : L'effet photoélectrique et ses applications
Contexte et données : Expérience de Lenard : électrode de zinc éclairée dans un tube à vide. Données : h = 6,63×10^−34 J·s ; Wext(Zn) = 4,3 eV ; me = 9,11×10^−31 kg ; 1 eV = 1,60×10^−19 J ; c = 3,00×10^8 m/s ; E = h·ν = h·c/λ. Partie 2 : panneau photovoltaïque rectangulaire 1 346 mm × 1 112 mm ; Plum = E×S. Lecture sur la figure 2 : puissance électrique maximale Pmax = 140 W pour un éclairement de 800 W/m². Consommation annuelle du particulier : 7 500 kWh, dont la moitié à couvrir ; rendement moyen annuel 10 % ; énergie surfacique reçue 4,1 kWh/m² par jour.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q7__012`
Question Q7 (0,5 pt) : Identifier le paramètre de la radiation qui influence la vitesse et le sens dans lequel le modifier pour l'augmenter.
Corrigé (pour toi seulement) : Seule la fréquence ν de la radiation varie dans l'expression : il faut augmenter ν (diminuer λ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Paramètre : la fréquence (ou longueur d'onde).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter ν (ou diminuer λ).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q7__013`
Question Q7 (0,5 pt) : Identifier le paramètre de la radiation qui influence la vitesse et le sens dans lequel le modifier pour l'augmenter.
Corrigé (pour toi seulement) : Seule la fréquence ν de la radiation varie dans l'expression : il faut augmenter ν (diminuer λ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Paramètre : la fréquence (ou longueur d'onde).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter ν (ou diminuer λ).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q7__014`
Question Q7 (0,5 pt) : Identifier le paramètre de la radiation qui influence la vitesse et le sens dans lequel le modifier pour l'augmenter.
Corrigé (pour toi seulement) : Seule la fréquence ν de la radiation varie dans l'expression : il faut augmenter ν (diminuer λ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Paramètre : la fréquence (ou longueur d'onde).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Augmenter ν (ou diminuer λ).
    → à la place, l'élève commet cette erreur : Dit d'augmenter la longueur d'onde.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q7__015`
Question Q7 (0,5 pt) : Identifier le paramètre de la radiation qui influence la vitesse et le sens dans lequel le modifier pour l'augmenter.
Corrigé (pour toi seulement) : Seule la fréquence ν de la radiation varie dans l'expression : il faut augmenter ν (diminuer λ).
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Paramètre : la fréquence (ou longueur d'onde).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter ν (ou diminuer λ).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q7__016`
Question Q7 (0,5 pt) : Identifier le paramètre de la radiation qui influence la vitesse et le sens dans lequel le modifier pour l'augmenter.
Corrigé (pour toi seulement) : Seule la fréquence ν de la radiation varie dans l'expression : il faut augmenter ν (diminuer λ).
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Ratures notées ~~mot barré~~.; Abréviations (cad, pcq, donc → « dc », environ → « env »).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Paramètre : la fréquence (ou longueur d'onde).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter ν (ou diminuer λ).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q7__017`
Question Q7 (0,5 pt) : Identifier le paramètre de la radiation qui influence la vitesse et le sens dans lequel le modifier pour l'augmenter.
Corrigé (pour toi seulement) : Seule la fréquence ν de la radiation varie dans l'expression : il faut augmenter ν (diminuer λ).
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Paramètre : la fréquence (ou longueur d'onde).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Augmenter ν (ou diminuer λ).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__002`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Expression littérale fausse : rapport inversé (a/b au lieu de b/a).
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %.
    → à la place, l'élève commet cette erreur : Donne η = 0,117 % (confusion pourcentage).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__003`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__004`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél max / Preçue avec Preçue = E·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__005`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél max / Preçue avec Preçue = E·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__006`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).; Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél max / Preçue avec Preçue = E·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__007`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__008`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Inverse le rapport (η = E·S/P > 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
    → à la place, l'élève commet cette erreur : Garde les dimensions en mm, rendement absurde.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %.
    → à la place, l'élève commet cette erreur : Donne η = 0,117 % (confusion pourcentage).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__009`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.; Fautes d'orthographe et d'accord nombreuses.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél max / Preçue avec Preçue = E·S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
    → à la place, l'élève commet cette erreur : Garde les dimensions en mm, rendement absurde.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__010`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Abréviations (cad, pcq, donc → « dc », environ → « env »).; Phrases incomplètes, style télégraphique.
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Facteur numérique oublié (½, 2, 10…) dans l'expression.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__011`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Fautes d'orthographe et d'accord nombreuses.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Inverse le rapport (η = E·S/P > 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__012`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Inverse le rapport (η = E·S/P > 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
    → à la place, l'élève commet cette erreur : Garde les dimensions en mm, rendement absurde.
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %.
    → à la place, l'élève commet cette erreur : Donne η = 0,117 % (confusion pourcentage).

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__013`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : L'élève donne le(s) résultat(s) final(aux) sans démarche, sans expression littérale ni justification.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Aucune démarche écrite : l'élève donne seulement le résultat, sans justification ni expression littérale.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__014`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél max / Preçue avec Preçue = E·S.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__015`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél max / Preçue avec Preçue = E·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %.
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__016`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η = Pél max / Preçue avec Preçue = E·S.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : η ≈ 12 %.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q8__017`
Question Q8 (0,75 pt) : Calculer le rendement du panneau dans les conditions optimales pour un éclairement de 800 W/m² (Pmax lue = 140 W).
Corrigé (pour toi seulement) : η = Pmax/(E·S) = 140 / (800×1,346×1,112) ≈ 0,117 soit 11,7 %.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η = Pél max / Preçue avec Preçue = E·S.
    → à la place, l'élève commet cette erreur : Inverse le rapport (η = E·S/P > 1).
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Pmax = 140 W et S = 1,346×1,112 m² (conversion mm → m).
    → à la place, l'élève commet cette erreur : Lecture graphique imprécise ou fausse (mauvaise graduation).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : η ≈ 12 %.
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__002`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 40 à 200 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie à produire = 3 750 kWh.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
    → à la place, l'élève commet cette erreur : Oublie le facteur 365 (raisonne sur une journée).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__003`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur le réalisme du projet.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__004`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Tout est juste sur le fond, mais la forme est très négligée (orthographe, abréviations, phrases télégraphiques, ordre un peu désordonné). Le fond doit rester irréprochable.
Défauts de forme (sans perte de points) : Ratures notées ~~mot barré~~.; Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur le réalisme du projet.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__005`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie à produire = 3 750 kWh.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur le réalisme du projet.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__006`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie à produire = 3 750 kWh.
    → à la place, l'élève commet cette erreur : Prend 7 500 kWh au lieu de la moitié.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur le réalisme du projet.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__007`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__008`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie à produire = 3 750 kWh.
    → à la place, l'élève commet cette erreur : Prend 7 500 kWh au lieu de la moitié.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__009`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
    → à la place, l'élève commet cette erreur : Oublie le facteur 365 (raisonne sur une journée).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
    → à la place, l'élève commet cette erreur : Erreur de puissance de 10 dans l'application numérique.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__010`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
    → à la place, l'élève commet cette erreur : Mauvaise valeur numérique recopiée depuis l'énoncé.
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__011`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie à produire = 3 750 kWh.
    → à la place, l'élève commet cette erreur : Prend 7 500 kWh au lieu de la moitié.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Conclusion contradictoire avec le résultat obtenu.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__012`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
    → à la place, l'élève commet cette erreur : Oublie le rendement de 10 %.
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__013`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 16 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Ordre des étapes désordonné mais toutes présentes.
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__014`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur le réalisme du projet.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__015`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie à produire = 3 750 kWh.
    → à la place, l'élève commet cette erreur : Étape logique manquante : passe directement à la conclusion.
- C2 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
    → à la place, l'élève commet cette erreur : Oublie le facteur 365 (raisonne sur une journée).
- C3 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
    → à la place, l'élève commet cette erreur : Erreur de calculatrice (parenthèses mal placées, résultat aberrant non vu).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur le réalisme du projet.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__016`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 30 à 140 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Énergie à produire = 3 750 kWh.
    → à la place, l'élève commet cette erreur : Argument faux ou sans rapport avec la question.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Commentaire sur le réalisme du projet.
    → à la place, l'élève commet cette erreur : Aucun commentaire.

### Fiche `l-effet-photoelectrique-et-ses-applications__Q9__017`
Question Q9 (1 pt) : Déterminer le nombre de panneaux à installer (moitié de 7 500 kWh/an, rendement 10 %, 4,1 kWh/m²/jour). Commenter. (Résolution de problème.)
Corrigé (pour toi seulement) : Énergie à produire : 3 750 kWh. Énergie électrique produite par m² et par an : 0,10×365×4,1 ≈ 150 kWh/m². Surface : 3 750/150 ≈ 25 m². Surface d'un panneau : 1,346×1,112 ≈ 1,50 m². N ≈ 25/1,50 ≈ 17 panneaux. Nombre raisonnable pour une toiture, projet réaliste.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 40 à 180 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie à produire = 3 750 kWh.
- C2 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Énergie électrique par m² et par an ≈ 150 kWh/m² (365 jours et rendement 10 %).
- C3 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Surface ≈ 25 m² puis N ≈ 17 panneaux (arrondi à l'entier supérieur).
- C4 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Commentaire sur le réalisme du projet.

---
## Exercice : L'odeur de jasmin
Contexte et données : Synthèse de l'éthanoate de benzyle (C9H10O2, ester) : C2H4O2 + C7H8O ⇄ C9H10O2 + H2O. Données : acide éthanoïque ρ = 1,05 g/mL, M = 60,1 g/mol ; alcool benzylique ρ = 1,04 g/mL, M = 108 g/mol ; ester ρ = 1,05 g/mL, M = 150 g/mol. Protocole : mélange contenant 75 % en volume d'alcool benzylique et 25 % d'acide éthanoïque, avec de l'acide sulfurique (catalyseur) ; 8 tubes de V = 2,0 mL dans un bain thermostaté ; à chaque date, le contenu d'un tube est versé dans de l'eau distillée glacée (étape C), puis l'acide restant est dosé par la soude à 0,20 mol/L. Tableau (t en min → n_ac en mmol) : 2,0 → 6,1 ; 5,5 → 4,1 ; 10,5 → 3,6 ; 15 → 3,3 ; 20 → 3,2 ; 30 → 3,1 ; 40 → 3,0 ; 60 → 2,9. Programme Python : ligne 7 n_0ac = 0.0087 ; ligne 18 à compléter (calcul de n_EB[i]). Courbe en annexe : n_EB tend vers 5,8 mmol ; n_EB = 2,9 mmol vers t ≈ 2 min ; la tangente à l'origine passe par le point M (3 min ; 0,0045 mol). À t = 20 min, v = 6,7×10^−3 mol·L^−1·min^−1. Alcool en excès, rendement de 67 %.

### Fiche `l-odeur-de-jasmin__Q10__002`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).
    → à la place, l'élève commet cette erreur : Mettre encore plus d'alcool alors qu'il est déjà en excès, sans justification.

### Fiche `l-odeur-de-jasmin__Q10__003`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : L'élève répond à côté de la question (il traite une autre notion ou recopie une partie du cours sans rapport). Aucun critère n'est satisfait : la copie ne contient AUCUN élément juste de la grille.
Défauts de forme (sans perte de points) : Phrases incomplètes, style télégraphique.; Notations personnelles (racine notée sqrt, exposants notés ^).
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).

### Fiche `l-odeur-de-jasmin__Q10__004`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève moyen : rédaction correcte mais parfois maladroite, quelques fautes, justifications présentes mais parfois incomplètes, utilise des abréviations (donc → « dc », c'est-à-dire → « cad »). — longueur 15 à 70 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).
    → à la place, l'élève commet cette erreur : Ajouter plus de catalyseur.

### Fiche `l-odeur-de-jasmin__Q10__005`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination d'un produit (Dean-Stark / distillation).

### Fiche `l-odeur-de-jasmin__Q10__006`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).
    → à la place, l'élève commet cette erreur : Définition approximative ou incomplète : il manque l'élément essentiel attendu.

### Fiche `l-odeur-de-jasmin__Q10__007`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination d'un produit (Dean-Stark / distillation).

### Fiche `l-odeur-de-jasmin__Q10__008`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination d'un produit (Dean-Stark / distillation).

### Fiche `l-odeur-de-jasmin__Q10__009`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).
    → à la place, l'élève commet cette erreur : Ajouter plus de catalyseur.

### Fiche `l-odeur-de-jasmin__Q10__010`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Bon élève : rédaction claire et structurée, vocabulaire scientifique précis, expressions littérales avant les applications numériques, peu de fautes, conclusion explicite. — longueur 20 à 90 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination d'un produit (Dean-Stark / distillation).

### Fiche `l-odeur-de-jasmin__Q10__011`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Excellent élève : réponse concise et rigoureuse, toutes les étapes justifiées, notations soignées, regard critique sur le résultat. Peut être très synthétique. — longueur 20 à 100 mots.
Situation : Copie entièrement juste et bien rédigée.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination d'un produit (Dean-Stark / distillation).

### Fiche `l-odeur-de-jasmin__Q10__012`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [VALIDÉ] la copie doit contenir clairement : Élimination d'un produit (Dean-Stark / distillation).

### Fiche `l-odeur-de-jasmin__Q10__013`
Question Q10 (0,25 pt) : Proposer une modification du protocole permettant d'optimiser le rendement.
Corrigé (pour toi seulement) : Éliminer un produit (l'eau) au fur et à mesure de sa formation, par exemple avec un montage Dean-Stark ou de distillation.
Profil : Élève en difficulté : phrases courtes ou incomplètes, nombreuses fautes d'orthographe et d'accord, vocabulaire approximatif, peu de justifications, calculs posés de façon désordonnée, oublie souvent les unités. Peut laisser un raisonnement en plan. — longueur 8 à 45 mots.
Situation : Copie ordinaire : l'élève réussit certains critères et en rate d'autres, comme indiqué ci-dessous.
Défauts de forme (sans perte de points) : aucun
Critères :
- C1 (0,25 pt) [RATÉ] la copie ne doit PAS contenir (même barré, même en partie) : Élimination d'un produit (Dean-Stark / distillation).
    → à la place, l'élève commet cette erreur : Ajouter plus de catalyseur.
